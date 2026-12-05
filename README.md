# OmniParse AI

OmniParse AI is a Python document intelligence platform for uploading, storing, processing, and analyzing documents through a FastAPI API. It combines PostgreSQL, pgvector, Redis, Celery, SQLAlchemy, and Alembic to provide a scalable foundation for retrieval-augmented generation and document search workflows.

## Features

- FastAPI REST API with automatic interactive documentation
- Multipart document upload endpoint
- Local document storage with SHA-256 deduplication
- PostgreSQL metadata persistence
- pgvector-ready database setup
- Redis-backed Celery task broker support
- Modular architecture for parsing, chunking, retrieval, generation, and evaluation
- Alembic database migrations
- Docker Compose services for PostgreSQL and Redis
- Health-check endpoint

## Current Status

The repository is under active development. The initial API and data model are implemented, including document upload and background task dispatch. Several subsystem directories are prepared for future implementation.

## Tech Stack

- **API:** FastAPI, Uvicorn
- **Language:** Python 3.13+
- **Data:** SQLAlchemy, PostgreSQL, pgvector
- **Migrations:** Alembic
- **Task Queue:** Celery + Redis
- **Configuration:** Pydantic Settings
- **Packaging:** uv / pyproject.toml
- **Containers:** Docker Compose

## Repository Structure

```text
.
├── src/
│   ├── api/              # FastAPI routes and Pydantic schemas
│   ├── chunking/         # Document chunking strategies
│   ├── core/             # Configuration, database, and Celery setup
│   ├── evaluation/       # Retrieval and generation evaluation tools
│   ├── generation/       # Answer and response generation
│   ├── models/           # SQLAlchemy database models
│   ├── parsing/          # Document parsing implementations
│   ├── retrieval/        # Search and vector retrieval
│   ├── services/         # Storage and domain services
│   ├── tasks/            # Celery task definitions
│   ├── utils/            # Shared utilities
│   └── workers/          # Worker entry points
├── alembic/              # Database migrations
├── data/                 # Data workspace
├── notebooks/            # Experiments and analysis notebooks
├── scripts/              # Utility scripts
├── storage/              # Locally uploaded documents
├── tests/
│   ├── unit/
│   └── integration/
├── docker-compose.yml
├── Dockerfile
└── pyproject.toml
```

## Prerequisites

Choose one setup method:

- Docker and Docker Compose
- Python 3.13+
- PostgreSQL with pgvector
- Redis
- [uv](https://docs.astral.sh/uv/) is optional but recommended

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/nawab-noddy/OmniParse-AI.git
cd OmniParse-AI
```

### 2. Configure environment variables

Create a `.env` file in the project root:

```dotenv
PROJECT_NAME=OmniParse AI
API_V1_STR=/api/v1

POSTGRES_SERVER=localhost
POSTGRES_USER=postgres
POSTGRES_PASSWORD=password123
POSTGRES_DB=doc_intelligence_db
POSTGRES_PORT=5432

REDIS_HOST=localhost
REDIS_PORT=6379
```

> The values above match the defaults used by the application and Docker Compose.

### 3. Start PostgreSQL and Redis

```bash
docker compose up -d
```

This starts:

- PostgreSQL with pgvector on port `5432`
- Redis on port `6379`

### 4. Install Python dependencies

Using uv:

```bash
uv sync
```

Or using pip:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Run database migrations

```bash
uv run alembic upgrade head
```

Or:

```bash
alembic upgrade head
```

### 6. Start the API

```bash
uv run uvicorn src.main:app --reload
```

Or:

```bash
uvicorn src.main:app --reload
```

The API is available at:

- Application: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Health: http://localhost:8000/health

## API Usage

### Health check

```http
GET /health
```

Example response:

```json
{
  "status": "ok"
}
```

### Upload a document

```http
POST /api/v1/documents/upload
Content-Type: multipart/form-data
```

Example with curl:

```bash
curl -X POST \
  -F "file=@/path/to/document.pdf" \
  http://localhost:8000/api/v1/documents/upload
```

Example response:

```json
{
  "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
  "file_name": "document.pdf",
  "content_type": "application/pdf",
  "file_size_bytes": 123456,
  "file_hash": "sha256-string",
  "status": "pending",
  "created_at": "2026-12-05T12:00:00Z"
}
```

Uploading the same file again returns the existing document instead of creating a duplicate. The `file_hash` is used for document deduplication.

## Background Processing

Celery is configured for asynchronous document processing. Start a worker with:

```bash
celery -A src.core.celery.celery_app worker --loglevel=info
```

Ensure PostgreSQL and Redis are running before starting the API or worker.

## Docker

Start the infrastructure services:

```bash
docker compose up -d
```

Stop and remove the containers:

```bash
docker compose down
```

Stop the containers and delete persistent volumes:

```bash
docker compose down -v
```

## Development

Run the test suite:

```bash
pytest
```

Run a specific test directory:

```bash
pytest tests/unit
pytest tests/integration
```

Create a migration after changing SQLAlchemy models:

```bash
alembic revision --autogenerate -m "describe change"
alembic upgrade head
```

## Roadmap

- Implement document parsing for PDF, DOCX, HTML, and text formats
- Add configurable chunking strategies
- Add embedding generation and vector storage
- Implement hybrid and semantic retrieval
- Add retrieval evaluation metrics
- Build RAG answer generation workflows
- Add document status and job tracking endpoints
- Add authentication and authorization
- Expand unit and integration test coverage
- Add a production-ready container setup

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes and add tests where applicable.
4. Run the test suite.
5. Open a pull request describing the update.

## License

No license is currently specified in this repository. Add a license file before reusing or distributing the project publicly.
