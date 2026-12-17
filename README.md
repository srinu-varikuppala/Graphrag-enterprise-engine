# Enterprise GraphRAG Engine with Retrieval Optimization Benchmarking

An end-to-end **Graph Retrieval-Augmented Generation (GraphRAG)** system that combines **Knowledge Graph Retrieval**, **Semantic Vector Search**, and **LLM-based Answer Generation** to improve factual accuracy and retrieval quality over traditional RAG systems.

The project automatically constructs a knowledge graph from enterprise documents, performs hybrid retrieval using both graph traversal and vector similarity search, generates graph-aware responses, and evaluates retrieval quality using **Benchmark Metrics** and **RAGAS**.

---

## Key Features

- Document ingestion from PDF files
- Semantic text chunking
- Sentence Transformer embeddings
- ChromaDB vector database
- LLM-based entity extraction
- LLM-based relationship extraction
- Automatic knowledge graph construction
- Neo4j graph database integration
- Community detection using Leiden Algorithm
- Community summarization
- Hybrid Retrieval (Graph + Vector)
- Fusion Ranking
- Graph-aware Answer Generation
- Benchmark Evaluation
- RAGAS Evaluation
- FastAPI REST API
- Swagger Interactive API Documentation

---

## Project Workflow

```text
PDF Documents
      │
      ▼
Document Cleaning
      │
      ▼
Semantic Chunking
      │
      ▼
Sentence Embeddings
      │
      ▼
ChromaDB Vector Store
      │
      ├──────────────────────────────┐
      ▼                              │
Entity Extraction                    │
      │                              │
Relation Extraction                  │
      ▼                              │
Knowledge Graph                      │
      ▼                              │
Neo4j                               │
      ▼                              │
Community Detection                  │
      ▼                              │
Community Summaries                  │
      └──────────────┐               │
                     ▼               ▼
             Hybrid Retriever (Graph + Vector)
                     │
                     ▼
                Fusion Ranker
                     │
                     ▼
           Graph-aware Generator
                     │
                     ▼
              Final AI Answer
                     │
                     ▼
         Benchmark & RAGAS Evaluation
`
---

# Project Structure

```text
graphrag-engine/
│
├── api/                          # FastAPI application
│   ├── main.py                   # FastAPI entry point
│   ├── routes.py                 # REST API endpoints
│   ├── schemas.py                # Request & response models
│   └── services.py               # Connects API with GraphRAG pipeline
│
├── benchmarking/                 # Evaluation entry scripts
│   ├── run_benchmark.py          # Baseline RAG vs GraphRAG comparison
│   └── run_ragas.py              # Automated RAGAS evaluation
│
├── chunking/                     # Document chunking
│   └── chunker.py                # Semantic text chunking
│
├── data/
│   └── raw/                      # Source PDF documents
│
├── embedding/                    # Embedding generation
│   └── embedder.py               # SentenceTransformer embeddings
│
├── eval/                         # Evaluation framework
│   ├── baseline_runner.py        # Executes baseline RAG pipeline
│   ├── benchmark.py              # Loads benchmark questions
│   ├── evaluator.py              # Runs benchmark evaluation
│   ├── graph_runner.py           # Executes GraphRAG pipeline
│   ├── metrics.py                # Accuracy and retrieval metrics
│   ├── ragas_dataset.py          # Builds RAGAS dataset
│   ├── ragas_eval.py             # Executes RAGAS evaluation
│   └── test_questions.json       # Benchmark dataset
│
├── generation/                   # Answer generation
│   ├── generator.py              # Baseline RAG generator
│   └── graph_generator.py        # Graph-aware answer generator
│
├── graph/                        # Knowledge Graph pipeline
│   ├── community_detection.py    # Leiden community detection
│   ├── community_summarizer.py   # Community summaries
│   ├── entity_extractor.py       # LLM entity extraction
│   ├── graph_builder.py          # Knowledge graph construction
│   ├── graph_utils.py            # Graph utility functions
│   ├── neo4j_manager.py          # Neo4j operations
│   └── relation_extractor.py     # LLM relationship extraction
│
├── ingestion/                    # Document ingestion
│   ├── cleaner.py                # Document preprocessing
│   └── loader.py                 # PDF loading
│
├── retrieval/                    # Retrieval pipeline
│   ├── fusion_ranker.py          # Context fusion & ranking
│   ├── graph_retriever.py        # Graph traversal retrieval
│   ├── hybrid_retriever.py       # Graph + Vector retrieval
│   └── retriever.py              # ChromaDB vector retrieval
│
├── utils/
│   ├── cache_manager.py          # Benchmark/API cache
│   └── llm.py                    # Shared OpenRouter client
│
├── vector_store/
│   └── chroma_store.py           # ChromaDB operations
│
├── config.py                     # Project configuration
├── main.py                       # End-to-end pipeline runner
│
├── requirements_core.txt         # Core project dependencies
├── requirements_ragas.txt        # RAGAS evaluation dependencies
├── README.md
└── .gitignore
```

---

## Folder Responsibilities

| Folder | Responsibility |
|---------|----------------|
| **api** | FastAPI application exposing GraphRAG as REST APIs |
| **benchmarking** | Scripts for benchmark and RAGAS evaluation |
| **chunking** | Semantic document chunking |
| **embedding** | Generates vector embeddings |
| **eval** | Benchmark framework and RAGAS evaluation |
| **generation** | Baseline and Graph-aware answer generation |
| **graph** | Knowledge graph construction and analysis |
| **ingestion** | PDF loading and preprocessing |
| **retrieval** | Hybrid retrieval and fusion ranking |
| **utils** | Shared utilities (LLM client, caching, helpers) |
| **vector_store** | ChromaDB storage and retrieval |
| **data/raw** | Input PDF documents |``
---

# Technology Stack

The project combines modern LLM, Retrieval-Augmented Generation (RAG), Knowledge Graph, and API technologies to build a complete enterprise GraphRAG system.

| Category | Technologies |
|----------|--------------|
| **Programming Language** | Python 3.11.9 |
| **LLM Provider** | OpenRouter API |
| **Language Models** | OpenRouter Free Models |
| **Frameworks** | LangChain |
| **Embeddings** | SentenceTransformers |
| **Vector Database** | ChromaDB |
| **Knowledge Graph** | NetworkX, Neo4j |
| **Graph Algorithms** | Leiden Algorithm, python-igraph |
| **Document Processing** | PyMuPDF |
| **Machine Learning** | NumPy, Pandas, Scikit-learn |
| **Evaluation** | RAGAS |
| **API Framework** | FastAPI |
| **ASGI Server** | Uvicorn |
| **Configuration** | python-dotenv |

---

## Core Libraries

### LLM & Orchestration

- OpenAI Python SDK (OpenRouter compatible)
- LangChain
- LangChain Community
- LangChain OpenAI

### Retrieval

- ChromaDB
- Sentence Transformers

### Knowledge Graph

- NetworkX
- Neo4j
- python-igraph
- leidenalg

### Document Processing

- PyMuPDF

### Evaluation

- RAGAS
- HuggingFace Datasets

### Backend API

- FastAPI
- Uvicorn

### Utilities

- NumPy
- Pandas
- Scikit-learn
- tqdm
- python-dotenv

---

## Development Environment

| Component | Version |
|----------|---------|
| Python | 3.11.9 |
| Operating System | Windows (Development) |
| IDE | PyCharm |
| Package Manager | pip |
| Virtual Environment | venv |

---

## Project Highlights

- End-to-end GraphRAG pipeline
- Knowledge Graph construction from unstructured PDFs
- Hybrid Retrieval (Graph + Vector Search)
- Fusion Ranking for context optimization
- Graph-aware LLM response generation
- Automatic Benchmark Evaluation
- RAGAS Evaluation Pipeline
- REST API with FastAPI
- Interactive Swagger Documentation

---

# Installation

Follow the steps below to set up the Enterprise GraphRAG Engine on your local machine.

## 1. Clone the Repository

```bash
git clone https://github.com/srinu-varikuppala/graphrag-enterprise-engine.git

cd graphrag-enterprise-engine
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

---

## 3. Verify Python Version

The project is developed and tested with:

```text
Python 3.11.9
```

Verify your installation:

```bash
python --version
```

---

## 4. Install Core Dependencies

```bash
pip install -r requirements_core.txt
```

This installs all libraries required for:

- Document ingestion
- Embeddings
- ChromaDB
- Knowledge Graph construction
- Hybrid Retrieval
- Graph-aware Generation
- FastAPI

---

## 5. Install Evaluation Dependencies (Optional)

To enable RAGAS evaluation:

```bash
pip install -r requirements_ragas.txt
```

This installs:

- ragas
- datasets

> **Note:** RAGAS currently works reliably with **Python 3.11.x**. Python 3.14 is not officially supported at the time of development.

---

## 6. Configure Environment Variables

Create a `.env` file in the project root.

Example:

```env
OPENROUTER_API_KEY=your_openrouter_api_key

NEO4J_URI=bolt://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=your_password
```

---

## 7. Start Neo4j

Ensure your local Neo4j database is running before executing the graph pipeline.

Default connection:

```text
bolt://localhost:7687
```

---

## 8. Add Documents

Place your PDF documents inside:

```text
data/raw/
```

These documents will be used to build the Knowledge Graph and Vector Database.

---

## 9. Build the Knowledge Base

Run the complete ingestion pipeline:

```bash
python main.py
```

This will:

- Load PDF documents
- Clean document text
- Perform semantic chunking
- Generate embeddings
- Store vectors in ChromaDB
- Extract entities
- Extract relationships
- Build the Knowledge Graph
- Upload the graph to Neo4j
- Detect graph communities
- Generate community summaries

---

## 10. Launch the REST API

```bash
python -m uvicorn api.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```
---

# Usage

The project supports multiple execution modes, including end-to-end pipeline execution, benchmarking, RAGAS evaluation, and REST API deployment.

---

## 1. Build the GraphRAG Knowledge Base

Run the complete pipeline to process documents and construct the knowledge graph.

```bash
python main.py
```

This pipeline performs:

- PDF Loading
- Document Cleaning
- Semantic Chunking
- Embedding Generation
- ChromaDB Indexing
- Entity Extraction
- Relationship Extraction
- Knowledge Graph Construction
- Neo4j Integration
- Community Detection
- Community Summarization

---

## 2. Run Benchmark Evaluation

Compare the performance of **Baseline RAG** and **GraphRAG**.

```bash
python benchmarking/run_benchmark.py
```

The benchmark evaluates:

- Baseline RAG
- GraphRAG
- Retrieval Quality
- Answer Accuracy

---

## 3. Run RAGAS Evaluation

Evaluate the GraphRAG system using the RAGAS framework.

```bash
python benchmarking/run_ragas.py
```

The evaluation computes:

- Faithfulness
- Answer Relevancy
- Context Precision
- Context Recall

Generated reports are exported as:

```text
benchmarking/results/ragas_results.json
benchmarking/results/ragas_report.txt
```

---

## 4. Launch the REST API

Start the FastAPI server.

```bash
python -m uvicorn api.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

---

## 5. Example API Request

### POST `/ask`

Request:

```json
{
    "question": "What is Generative AI?"
}
```

Example Response:

```json
{
    "question": "What is Generative AI?",
    "answer": "Generative AI is ...",
    "contexts": [
        "...",
        "...",
        "..."
    ]
}
```

---

## 6. API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/` | Health check |
| GET | `/info` | Project information |
| POST | `/ask` | Query the GraphRAG system |

---

## 7. Expected Workflow

```text
Place PDFs
      │
      ▼
python main.py
      │
      ▼
Build Knowledge Graph
      │
      ▼
Start FastAPI
      │
      ▼
Send Questions
      │
      ▼
Receive Graph-aware Answers
      │
      ▼
Run Benchmark
      │
      ▼
Run RAGAS Evaluation
```
---

# System Architecture

The Enterprise GraphRAG Engine combines **Knowledge Graph Retrieval** with **Semantic Vector Search** to improve retrieval quality and answer generation over traditional Retrieval-Augmented Generation (RAG) systems.

```text
                              Enterprise GraphRAG Engine
┌──────────────────────────────────────────────────────────────────────────────┐
│                              DOCUMENT INGESTION                             │
└──────────────────────────────────────────────────────────────────────────────┘

                PDF Documents (data/raw)
                         │
                         ▼
                ┌─────────────────┐
                │   PDF Loader    │
                └─────────────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Text Cleaning   │
                └─────────────────┘
                         │
                         ▼
                ┌─────────────────┐
                │Semantic Chunking│
                └─────────────────┘
                         │
        ┌────────────────┴────────────────┐
        ▼                                 ▼
┌──────────────────┐              ┌─────────────────────┐
│ Sentence          │              │ Entity Extraction   │
│ Embeddings        │              │ (LLM)               │
└──────────────────┘              └─────────────────────┘
        │                                 │
        ▼                                 ▼
┌──────────────────┐              ┌─────────────────────┐
│ ChromaDB         │              │ Relation Extraction │
│ Vector Store     │              │ (LLM)               │
└──────────────────┘              └─────────────────────┘
                                           │
                                           ▼
                               ┌────────────────────────┐
                               │ Knowledge Graph        │
                               │ (NetworkX)             │
                               └────────────────────────┘
                                           │
                                           ▼
                               ┌────────────────────────┐
                               │ Neo4j Graph Database   │
                               └────────────────────────┘
                                           │
                                           ▼
                               ┌────────────────────────┐
                               │ Community Detection    │
                               │ (Leiden Algorithm)     │
                               └────────────────────────┘
                                           │
                                           ▼
                               ┌────────────────────────┐
                               │ Community Summaries    │
                               └────────────────────────┘

══════════════════════════════════════════════════════════════════════════════════

                            QUESTION ANSWERING PIPELINE

                               User Question
                                     │
                                     ▼
                      ┌───────────────────────────────┐
                      │ Hybrid Retriever              │
                      │                               │
                      │ • Graph Retrieval             │
                      │ • Vector Retrieval            │
                      └───────────────────────────────┘
                                     │
                                     ▼
                      ┌───────────────────────────────┐
                      │ Fusion Ranker                 │
                      └───────────────────────────────┘
                                     │
                                     ▼
                      ┌───────────────────────────────┐
                      │ Graph-aware Generator         │
                      └───────────────────────────────┘
                                     │
                                     ▼
                             Final AI Answer

══════════════════════════════════════════════════════════════════════════════════

                              EVALUATION PIPELINE

                  Benchmark Questions
                           │
                           ▼
              ┌───────────────────────────┐
              │ Baseline RAG              │
              └───────────────────────────┘
                           │
                           ▼
              ┌───────────────────────────┐
              │ Enterprise GraphRAG       │
              └───────────────────────────┘
                           │
                           ▼
              ┌───────────────────────────┐
              │ Benchmark Metrics         │
              └───────────────────────────┘
                           │
                           ▼
              ┌───────────────────────────┐
              │ RAGAS Evaluation          │
              │                           │
              │ • Faithfulness            │
              │ • Answer Relevancy        │
              │ • Context Precision       │
              │ • Context Recall          │
              └───────────────────────────┘
```
---

# Benchmark & Evaluation

A retrieval system should not only generate answers—it should also be evaluated quantitatively.

The Enterprise GraphRAG Engine includes **two complementary evaluation pipelines**:

1. **Benchmark Evaluation** — compares Baseline RAG and GraphRAG on a fixed set of benchmark questions.
2. **RAGAS Evaluation** — measures answer quality and retrieval effectiveness using reference-free evaluation metrics.

---

# Benchmark Pipeline

The benchmark framework evaluates the performance of two retrieval pipelines:

```text
                 Benchmark Questions
                         │
         ┌───────────────┴───────────────┐
         ▼                               ▼
 ┌──────────────────┐          ┌──────────────────┐
 │   Baseline RAG   │          │ Enterprise       │
 │                  │          │ GraphRAG         │
 └──────────────────┘          └──────────────────┘
         │                               │
         └───────────────┬───────────────┘
                         ▼
              Performance Comparison
                         │
                         ▼
          Benchmark Metrics & Analysis
```

---

## Benchmark Dataset

Benchmark questions are stored in:

```text
eval/test_questions.json
```

Each benchmark sample contains:

```json
{
    "question": "...",
    "ground_truth": "..."
}
```

The benchmark runner automatically executes every question through both retrieval pipelines.

---

## Evaluation Workflow

```text
Question
    │
    ▼
Baseline RAG
    │
    ▼
Generated Answer
    │
    ▼

Question
    │
    ▼
Enterprise GraphRAG
    │
    ▼
Generated Answer
    │
    ▼

Performance Comparison
```

---

# RAGAS Evaluation

The project includes an automated **RAGAS evaluation pipeline** for measuring retrieval quality and answer quality.

Pipeline:

```text
Benchmark Questions
        │
        ▼
Enterprise GraphRAG
        │
        ▼
Answer Generation
        │
        ▼
Context Collection
        │
        ▼
RAGAS Dataset Builder
        │
        ▼
RAGAS Evaluation
        │
        ▼
JSON Results + Report
```

---

## RAGAS Dataset Format

Each evaluation sample contains:

| Field | Description |
|---------|-------------|
| question | User question |
| answer | Generated answer |
| contexts | Retrieved document chunks |
| ground_truth | Expected answer |

---

# Evaluation Metrics

The following metrics are automatically computed.

| Metric | Purpose |
|---------|----------|
| Faithfulness | Measures whether the generated answer is supported by the retrieved context. |
| Answer Relevancy | Measures how well the answer addresses the user's question. |
| Context Precision | Measures how much of the retrieved context is actually useful. |
| Context Recall | Measures whether the retrieval pipeline found all important supporting information. |

---

## Output Files

Benchmark execution:

```bash
python benchmarking/run_benchmark.py
```

RAGAS execution:

```bash
python benchmarking/run_ragas.py
```

Generated reports:

```text
benchmarking/results/

├── ragas_results.json
└── ragas_report.txt
```

---

# Sample Benchmark Output

```text
========================================================
RUNNING EVALUATION
========================================================

Question:
What is Generative AI?

Baseline Answer:
Generative AI is ...

GraphRAG Answer:
Generative AI is a class of AI models that generate new
content by learning patterns from training data...

Winner:
GraphRAG
```

---

# Sample RAGAS Report

```text
========================================================
RAGAS EVALUATION
========================================================

Faithfulness      : 0.93

Answer Relevancy  : 0.95

Context Precision : 0.91

Context Recall    : 0.94
```

---

# Why Two Evaluation Pipelines?

Traditional benchmark evaluation measures **task performance** by comparing generated answers against expected outputs.

RAGAS complements this by evaluating **retrieval quality and answer grounding**, helping identify hallucinations, irrelevant context, and incomplete retrieval.

Using both approaches provides a more comprehensive assessment of GraphRAG system performance.

---

# Current Capabilities

The evaluation framework supports:

- Baseline RAG evaluation
- GraphRAG evaluation
- Automated benchmark execution
- RAGAS dataset generation
- Automatic RAGAS scoring
- JSON result export
- Human-readable report generation
- Modular evaluation pipeline for future metric extensions

## Neo4j Knowledge Graph

![Neo4j Graph](docs/screenshots/neo4j_graph.png)

## FastAPI Swagger UI

![Swagger UI](docs/screenshots/swagger_ui.png)

## API Response

![API Response](docs/screenshots/api_response.png)
## API Response

![API Response](docs/screenshots/api_response1.png)
## API Response

![API Response](docs/screenshots/api_response2.png)

## Evaluation Reports

### Benchmark Report

See the complete benchmark results here:

- `benchmarking/results/benchmark_report.txt`

### RAGAS Evaluation

See the complete RAGAS evaluation report here:

- `benchmarking/results/ragas_report.txt`

## Future Improvements

The current implementation provides a complete GraphRAG pipeline with benchmarking and evaluation. Future enhancements include:

- Add support for multiple LLM providers (OpenAI, Gemini, Anthropic, Ollama, Azure OpenAI).
- Implement streaming responses in the FastAPI API.
- Support incremental document ingestion without rebuilding the entire knowledge graph.
- Introduce advanced graph traversal algorithms for improved retrieval.
- Add reranking using Cross-Encoder or LLM-based rerankers.
- Build a web-based chat interface for interactive GraphRAG querying.
- Containerize the application using Docker and Docker Compose.
- Add CI/CD workflows using GitHub Actions.
- Deploy the API on cloud platforms such as AWS, Azure, or GCP.
- Extend evaluation with larger benchmark datasets and additional RAGAS metrics.

## Contributing

Contributions are welcome.

If you would like to improve this project:

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

Please ensure that new features include appropriate documentation and maintain the existing project structure.
## Acknowledgements

This project was built using the following open-source technologies and research:

- OpenAI
- OpenRouter
- LangChain
- ChromaDB
- Neo4j
- NetworkX
- Leiden Algorithm
- Sentence Transformers
- FastAPI
- Hugging Face Transformers
- RAGAS

Special thanks to the open-source AI community for providing the tools and libraries that made this project possible.
