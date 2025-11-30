# 🔧 Corrective RAG (CRAG)

An advanced Retrieval-Augmented Generation system that intelligently corrects and enhances document retrieval through self-reflection and web search integration.

## 🎯 What is Corrective RAG?

Corrective RAG (CRAG) is an enhanced version of traditional RAG that adds a **self-correction mechanism** to improve the quality and relevance of retrieved documents. Unlike standard RAG systems that blindly use whatever documents are retrieved, CRAG evaluates the relevance of retrieved documents and takes corrective actions when needed.

## 🔄 How It Works

```mermaid
graph TD
    A[User Question] --> B[Document Retrieval]
    B --> C[Document Grading]
    C --> D{Are docs relevant?}
    D -->|Yes| E[Generate Answer]
    D -->|No| F[Web Search]
    F --> G[Combine Results]
    G --> E
    E --> H[Final Answer]
```

## 🆚 Corrective RAG vs Traditional RAG

| Feature | Traditional RAG | Corrective RAG |
|---------|----------------|----------------|
| **Document Evaluation** | ❌ Uses all retrieved docs | ✅ Grades document relevance |
| **Error Correction** | ❌ No self-correction | ✅ Triggers web search for poor results |
| **Quality Control** | ❌ No quality assessment | ✅ Filters irrelevant documents |
| **Fallback Mechanism** | ❌ Limited to knowledge base | ✅ Web search as backup |
| **Accuracy** | 📊 Baseline performance | 📈 Improved accuracy through correction |

## 🏗️ Architecture

### Core Components

1. **Retrieval Grader** - Evaluates document relevance using LLM
2. **Document Filter** - Removes irrelevant documents
3. **Web Search** - Fetches additional context when needed
4. **Generation Chain** - Produces final answers
5. **State Graph** - Orchestrates the entire workflow

### Key Features

- 🎯 **Smart Document Grading**: Uses Gemini 2.5 Flash to evaluate document relevance
- 🌐 **Web Search Integration**: Tavily search for additional context
- 🔄 **Self-Correction Loop**: Automatically improves poor retrievals
- 📊 **Vector Database**: ChromaDB with HuggingFace embeddings
- 🧠 **LangGraph Workflow**: Sophisticated state management

## 🚀 Quick Start

### Clone Repository

```bash
git clone https://github.com/Divyanshu9382/Corrective-RAG.git
cd Corrective-RAG
```

### Prerequisites

```bash
pip install -r requirements.txt
```

### Environment Setup

Create a `.env` file:

```env
GOOGLE_APPLICATION_CREDENTIALS=path/to/service-account.json
GOOGLE_CLOUD_PROJECT=your-project-id
TAVILY_API_KEY=your-tavily-key
LANGSMITH_API_KEY=your-langsmith-key
LANGSMITH_PROJECT=Corrective-Rag
```

### Usage

1. **Run Ingestion** (First time only):
```bash
python ingestion.py
```

2. **Start the RAG System**:
```bash
python main.py
```

3. **Run Tests**:
```bash
pytest graph/chains/tests/
```

## 📁 Project Structure

```
Corrective RAG/
├── graph/
│   ├── chains/           # LLM chains and prompts
│   │   ├── generation.py
│   │   ├── retrieval_grader.py
│   │   └── tests/
│   ├── nodes/            # Graph nodes
│   │   ├── generate.py
│   │   ├── grade_documents.py
│   │   ├── retrieve.py
│   │   └── web_search.py
│   ├── graph.py          # Main workflow graph
│   └── state.py          # State management
├── ingestion.py          # Document processing
├── main.py              # Entry point
└── .env                 # Environment variables
```

## 🔧 Configuration

### Embedding Model
- **Model**: `sentence-transformers/all-mpnet-base-v2`
- **Dimensions**: 768
- **Provider**: HuggingFace (Free, no quotas)

### LLM Configuration
- **Model**: Gemini 2.5 Flash
- **Temperature**: 0 (deterministic)
- **Provider**: Google Vertex AI

### Vector Database
- **Database**: ChromaDB
- **Persistence**: Local `.chroma/` directory
- **Collection**: `rag-chroma`

## 🧪 Testing

The project includes comprehensive tests with mocking to avoid API calls:

```bash
# Test retrieval grader
pytest graph/chains/tests/test_chains.py::test_retrival_grader_answer_yes

# Test generation chain
pytest graph/chains/tests/test_chains.py::test_generation_chain
```

## 🎯 Benefits of Corrective RAG

1. **Higher Accuracy**: Self-correction improves answer quality
2. **Robust Fallbacks**: Web search when local knowledge fails
3. **Quality Control**: Filters out irrelevant documents
4. **Transparency**: Clear grading of document relevance
5. **Scalability**: Handles diverse query types effectively

## 🔮 Future Enhancements

- [ ] Multi-modal document support
- [ ] Advanced reranking algorithms
- [ ] Real-time learning from corrections
- [ ] Custom grading criteria
- [ ] Performance analytics dashboard

## 📚 References

- [Corrective Retrieval Augmented Generation (CRAG)](https://arxiv.org/abs/2401.15884)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)
- [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request


---

**Built with ❤️ using LangChain, LangGraph, and Google Vertex AI**