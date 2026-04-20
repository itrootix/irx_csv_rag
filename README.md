# CSV RAG System - Complete Guide

Welcome to the **CSV Retrieval-Augmented Generation (RAG) System**. This system ingests CSV data, natively converts its text into mathematical vector embeddings utilizing the Ollama Mistral model, stores them efficiently in a local PostgreSQL database via `pgvector`, and provides natural semantic lookup features to answer queries correctly and rapidly.

---

## 🏗️ Architecture & Technologies

- **Vector Database**: PostgreSQL 16 equipped with the `pgvector` extension.
- **Large Language Model (LLM)**: Local inference natively powered by **Ollama** utilizing the **Mistral** 7B model. Provides generation and embeddings.
- **Backend Frame**: Python 3 orchestrating ingestion and contextual searches.
- **Dimensionality**: Fixed at **4096 dimensions** specific to Mistral's embedding properties.
- **Distance Metric**: Mathematical internal vector Cosine Distance `(<->)`.

---

## 🛠️ Step 1: Services Setup

Before running the code, start the data sources. Ensure Docker and Ollama are installed and running locally.

### 1. Boot up the Vector Database (Docker)
We use Docker Compose to provide a standalone PostgreSQL service with `pgvector` pre-installed without interfering with any native local PostgreSQL instances.

Run the following command:
```bash
docker-compose up -d
```
*Note*: The container is mapped to `localhost:5433` actively to omit conflicts with any existing `5432` Windows Postgres instances.

### 2. Verify Ollama Model
Confirm Ollama is serving the model natively. Run:
```bash
ollama run mistral
```

---

## ⚙️ Step 2: Database Initialization

Once the database is awake, we must initialize the correct schemas tailored structurally around Mistral model dimensions (4096) and prepare metadata constraints.

Execute the setup pipeline:
```bash
python setup_pgvector.py
```
**What this step implements**:
1. Confirms connection mapping specifically to Port `5433`.
2. Automatically generates mapping and index schema properties under the `rag_db` instance.
3. Provisions a schema explicitly assigning the dimensionality vector configuration: `vector(4096)`.

---

## 🚀 Step 3: Application Usage

The main interactive hub controls our ingestion and data answering protocols. 

Run the main application:
```bash
python -m app.main
```

### Option 1: Run Ingestion
Running Ingestion reads your target CSVs located under `/data`. 
**What this step implements**:
- Extracts textual characteristics.
- Transmits batches natively to Ollama (`localhost:11434`) yielding a 4096 sequence vector.
- Executes safe storage passing explicit `%s::vector` bounds so that the RDBMS automatically associates the values securely with vector columns over arbitrary numeric arrays.

### Option 2: Query RAG
When selecting Query RAG, type a natural query (e.g., *what to do when Printer on floor 3 not printing*).
**What this step implements**:
- Passes natural text into Ollama obtaining a similarity reference matrix.
- Pushes embeddings mapped safely via literal pg-cast strings avoiding standard memory translation faults to the similarity calculation module.
- Pulls top corresponding records mapping `top_k` results evaluating minimum Cosine Distances.
- Generates precise, locally resolved contextual resolutions without pinging external AI domains.

---

## 📂 Project Structure Integrity

We have aggressively cleaned obsolete duplicate configuration definitions for structural integrity maintaining:
- `docker-compose.yml`: Centralized orchestrator.
- `setup_pgvector.py`: Sole initialization script responsible for strict setup bindings.
- `app/`: Production codebase.
- `data/`: CSV resources.

Welcome to a truly autonomous localized semantic data engine!
