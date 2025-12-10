"""Retrieval Agent: fetch similar projects from ChromaDB."""

from typing import List, Dict, Any, Optional

import chromadb
from chromadb.config import Settings
from openai import OpenAI

import config


class RetrievalAgent:
    """Wraps ChromaDB semantic retrieval."""

    def __init__(
        self,
        collection_name: str = config.COLLECTION_NAME,
        db_path: str = config.CHROMA_DB_PATH,
        embedding_model: str = config.EMBEDDING_MODEL,
        openai_client: Optional[OpenAI] = None,
    ) -> None:
        self.embedding_model = embedding_model
        self.client = openai_client or OpenAI(api_key=config.OPENAI_API_KEY)
        self.chroma = chromadb.PersistentClient(
            path=db_path, settings=Settings(anonymized_telemetry=False)
        )
        self.collection = self.chroma.get_collection(collection_name)

    def _embed(self, text: str) -> List[float]:
        response = self.client.embeddings.create(
            model=self.embedding_model,
            input=[text],
        )
        return response.data[0].embedding

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        chunk_type: Optional[str] = "overview",
        metadata_filters: Optional[Dict[str, Any]] = None,
    ) -> List[Dict[str, Any]]:
        """
        Perform semantic search with optional metadata filtering.

        Args:
            query: user query text
            top_k: number of results to return
            chunk_type: restrict to a specific chunk type (overview/features/lessons/tech_stack)
            metadata_filters: additional filters, e.g. {"tags": {"$contains": "multi-agent"}}
        """
        embedding = self._embed(query)
        where: Dict[str, Any] = {}

        if chunk_type:
            where["chunk_type"] = chunk_type
        if metadata_filters:
            where.update(metadata_filters)

        results = self.collection.query(
            query_embeddings=[embedding],
            n_results=top_k,
            where=where or None,
        )

        # Format results
        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        ids = results.get("ids", [[]])[0]
        distances = results.get("distances", [[]])[0]

        formatted: List[Dict[str, Any]] = []
        for doc, meta, doc_id, dist in zip(documents, metadatas, ids, distances):
            formatted.append(
                {
                    "id": doc_id,
                    "document": doc,
                    "metadata": meta,
                    "score": dist,
                }
            )
        return formatted

