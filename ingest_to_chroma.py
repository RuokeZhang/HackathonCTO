"""
RAG 导入脚本：将 hackathon 项目数据导入 ChromaDB 向量库

使用方法:
    1. 设置环境变量: export OPENAI_API_KEY="your-key"
    2. 运行: python ingest_to_chroma.py

功能:
    - 读取 winner_projects.json
    - 为每个项目创建多个语义分块 (overview, tech_stack, features, lessons)
    - 使用 OpenAI text-embedding-3-small 生成嵌入
    - 存入本地 ChromaDB
"""

import json
import os
from pathlib import Path
from typing import List, Dict, Any

import chromadb
from chromadb.config import Settings
from openai import OpenAI
from tqdm import tqdm

# 加载配置
try:
    import config
except ImportError:
    raise ImportError("config.py not found. Please create config.py with required settings.")

# ============== 配置 ==============
EMBEDDING_MODEL = config.EMBEDDING_MODEL
CHROMA_DB_PATH = config.CHROMA_DB_PATH
PROJECTS_FILE = config.PROJECTS_FILE
COLLECTION_NAME = config.COLLECTION_NAME

# ============== 分块策略 ==============

def create_chunks(project: Dict[str, Any]) -> List[Dict[str, Any]]:
    """
    把一个项目拆分成多个语义分块，便于不同类型的查询
    
    关键设计：每个块都是"自包含"的，包含足够的上下文信息
    这样即使用户问"多智能体用什么框架"，tech_stack 块也能被正确召回
    """
    project_id = project["id"]
    project_name = project["name"]
    project_type = project.get('project_type', 'unknown')
    tags = ', '.join(project.get('context', {}).get('tags', []))
    summary = project.get('summary', '')
    complexity = project.get('context', {}).get('complexity', 'unknown')
    
    chunks = []
    
    # 共享上下文（每个块都会包含）
    shared_context = f"Project: {project_name} | Type: {project_type} | Tags: {tags}"
    
    # 分块 1: 概述 (用于 "找类似项目" 查询)
    overview_text = f"""
{shared_context}
Summary: {summary}
Complexity: {complexity}
Experience Level: {project.get('context', {}).get('experience_level', 'unknown')}
""".strip()
    
    chunks.append({
        "id": f"{project_id}_overview",
        "text": overview_text,
        "chunk_type": "overview",
        "project_id": project_id,
        "project_name": project_name,
        "project_type": project_type,
        "tags": tags,
    })
    
    # 分块 2: 技术栈 (用于 "用什么技术" 查询)
    # 关键：包含 tags，这样"多智能体用什么框架"可以匹配到 multi-agent 标签
    tech_stack = project.get("tech_stack", {})
    tech_parts = []
    for category, items in tech_stack.items():
        if items:
            tech_parts.append(f"{category}: {', '.join(items)}")
    
    if tech_parts:
        tech_text = f"""
{shared_context}
Summary: {summary[:100]}...
Tech Stack:
{chr(10).join(tech_parts)}
""".strip()
        
        chunks.append({
            "id": f"{project_id}_tech_stack",
            "text": tech_text,
            "chunk_type": "tech_stack",
            "project_id": project_id,
            "project_name": project_name,
            "project_type": project_type,
            "tags": tags,
        })
    
    # 分块 3: 功能列表 (用于 "这个功能怎么做" 查询)
    features = project.get("features", [])
    if features:
        feature_lines = []
        for f in features:
            must_have = "[MUST]" if f.get("must_have") else "[OPTIONAL]"
            feature_lines.append(f"- {f['name']} | Difficulty: {f.get('difficulty', 'unknown')} | {must_have}")
        
        features_text = f"""
{shared_context}
Features:
{chr(10).join(feature_lines)}
""".strip()
        
        chunks.append({
            "id": f"{project_id}_features",
            "text": features_text,
            "chunk_type": "features",
            "project_id": project_id,
            "project_name": project_name,
            "project_type": project_type,
            "tags": tags,
        })
    
    # 分块 4: 经验教训 (用于 "有什么坑" 查询)
    lessons = project.get("lessons", [])
    if lessons:
        lessons_text = f"""
{shared_context}
Lessons Learned:
{chr(10).join(['- ' + l for l in lessons])}
""".strip()
        
        chunks.append({
            "id": f"{project_id}_lessons",
            "text": lessons_text,
            "chunk_type": "lessons",
            "project_id": project_id,
            "project_name": project_name,
            "project_type": project_type,
            "tags": tags,
        })
    
    return chunks


def get_embeddings(texts: List[str], client: OpenAI) -> List[List[float]]:
    """批量获取文本嵌入"""
    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=texts
    )
    return [item.embedding for item in response.data]


def main():
    # 初始化 OpenAI 客户端
    openai_client = OpenAI(api_key=config.OPENAI_API_KEY)
    
    # 初始化 ChromaDB
    chroma_client = chromadb.PersistentClient(
        path=CHROMA_DB_PATH,
        settings=Settings(anonymized_telemetry=False)
    )
    
    # 删除旧 collection (如果存在) 并创建新的
    try:
        chroma_client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass
    
    collection = chroma_client.create_collection(
        name=COLLECTION_NAME,
        metadata={"description": "Hackathon winning projects for RAG"}
    )
    
    # 加载项目数据
    projects_path = Path(__file__).parent / PROJECTS_FILE
    with open(projects_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    projects = data.get("projects", [])
    
    # 生成所有分块
    all_chunks = []
    for project in projects:
        chunks = create_chunks(project)
        all_chunks.extend(chunks)
    
    # 批量生成嵌入并导入
    batch_size = 50  # OpenAI 一次最多处理的文本数
    
    for i in tqdm(range(0, len(all_chunks), batch_size), desc="Ingesting"):
        batch = all_chunks[i:i + batch_size]
        
        # 获取嵌入
        texts = [chunk["text"] for chunk in batch]
        embeddings = get_embeddings(texts, openai_client)
        
        # 准备数据
        ids = [chunk["id"] for chunk in batch]
        metadatas = [
            {
                "project_id": chunk["project_id"],
                "project_name": chunk["project_name"],
                "chunk_type": chunk["chunk_type"],
                "project_type": chunk.get("project_type", ""),
                "tags": chunk.get("tags", ""),
            }
            for chunk in batch
        ]
        
        # 导入 ChromaDB
        collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=texts,
            metadatas=metadatas
        )
    
    # 只输出最终结果
    print(f"Done: {len(all_chunks)} chunks from {len(projects)} projects -> {CHROMA_DB_PATH}")


if __name__ == "__main__":
    main()
