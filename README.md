# HackathonCTO: AI-Powered Hackathon Planning Assistant

An intelligent multi-agent system that helps developers plan and execute winning hackathon projects by providing realistic scope recommendations, time estimates, and starter code generation based on successful hackathon projects.

## 🚀 Features

- **Smart Project Scoping**: AI analyzes your idea and suggests realistic MVP features
- **Realistic Time Estimates**: Based on 100+ real hackathon winning projects
- **Multi-Agent Architecture**: Retrieval, Scope, Critic, Time Estimator, and Cost Estimator agents
- **RAG-Powered Knowledge Base**: Vector search through curated hackathon project data
- **Code Generation**: GitHub MCP integration for instant starter repositories

## 🏗️ Architecture

```
Input: "I want to build a real-time collaboration tool in 48 hours"
       ↓
[Retrieval Agent] → [Scope Agent] → [Critic Agent]
       ↓              ↓               ↓
[Time Estimator] → [Cost Estimator] → [Code Generator]
       ↓              ↓               ↓
Output: Complete project plan with timeline and starter code
```

## 📋 Prerequisites

- Python 3.11+
- OpenAI API Key
- Git

## 🛠️ Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd mlops
   ```

2. **Create configuration**:
   ```bash
   cp config.example.py config.py
   # Edit config.py with your OpenAI API key
   ```

3. **Set up virtual environment**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. **Import project data to RAG**:
   ```bash
   python ingest_to_chroma.py
   ```

## 🎯 Usage

```python
from hackathon_cto import HackathonCTO

assistant = HackathonCTO()
plan = assistant.plan_project(
    idea="Real-time collaborative whiteboard",
    constraints={
        "duration_hours": 48,
        "team_size": 3,
        "tech_stack": ["Python", "React"]
    }
)
print(plan)
```

## 📊 Data Sources

The system learns from 100+ manually curated hackathon winning projects from:
- Devpost winners
- GitHub trending repositories
- MLH hackathon archives

## 🔧 Configuration

Create a `config.py` file with:

```python
# OpenAI API Key
OPENAI_API_KEY = "your-openai-api-key"

# Embedding model settings
EMBEDDING_MODEL = "text-embedding-3-small"

# ChromaDB settings
CHROMA_DB_PATH = "./chroma_db"
COLLECTION_NAME = "hackathon_projects"

# Data files
PROJECTS_FILE = "winner_projects.json"
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## 📄 License

MIT License - see [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for GPT models and embeddings
- ChromaDB for vector database
- Anthropic for Claude integration
- All the hackathon communities for inspiration


