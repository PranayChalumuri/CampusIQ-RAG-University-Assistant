# CampusIQ — RAG-Powered University Knowledge Assistant

CampusIQ is a locally run university knowledge assistant that uses Retrieval-Augmented Generation (RAG) to answer questions from a curated set of university documents. It combines a lightweight web chat interface, a Python FastAPI backend, Amazon Bedrock Knowledge Bases retrieval, and Amazon Nova Lite response generation.

> **Current project status:** The frontend and FastAPI backend run locally on the developer's machine. Amazon S3 and Amazon Bedrock provide document storage, managed knowledge-base retrieval, embeddings, and model inference. The application is not deployed as a public website or hosted on EC2.

## Features

- Chat-style web interface built with HTML, CSS, and JavaScript.
- FastAPI endpoints for health checks and question answering.
- Retrieval from an Amazon Bedrock Knowledge Base.
- Grounded answer generation using Amazon Nova Lite through the Bedrock Converse API.
- Source metadata returned by the chat API.
- A prompt that instructs the model to answer from retrieved university context and acknowledge when the context does not contain the answer.
- Fictional Northbridge University documents for safe demonstration and testing.

## Architecture

```text
Student
  |
  v
Local web frontend (HTML / CSS / JavaScript)
  |
  | POST /api/v1/chat
  v
Local FastAPI backend
  |
  +---- Amazon Bedrock Knowledge Bases Retrieve
  |        |
  |        +---- S3 university documents
  |        +---- Titan Text Embeddings V2
  |        +---- Managed vector storage / retrieval
  |
  +---- Amazon Bedrock Converse
           |
           +---- Amazon Nova Lite
  |
  v
Answer returned to the frontend
```

The backend performs retrieval and answer generation as separate operations: it calls the Knowledge Bases `Retrieve` API, then sends the retrieved context and question to Nova Lite using the Bedrock `Converse` API. It does not use `RetrieveAndGenerate`.

### AWS services and configuration

| Component | Current configuration |
|---|---|
| Document storage | Amazon S3 |
| Knowledge-base retrieval | Amazon Bedrock Knowledge Bases |
| Embedding model | Amazon Titan Text Embeddings V2 |
| Vector store | Amazon S3 Vectors (managed Knowledge Base configuration) |
| Answer-generation model | Amazon Nova Lite |
| AWS Region | `us-east-1` |
| Knowledge Base | Configured through `BEDROCK_KNOWLEDGE_BASE_ID` |

The sample dataset represents **Northbridge University**, a fictional institution. Replace it with authorized documents before adapting the project for a real university.

## Repository structure

```text
CampusIQ-RAG-University-Assistant/
├── backend/
│   ├── app/
│   │   ├── api/routes/
│   │   │   ├── chat.py
│   │   │   └── health.py
│   │   ├── services/
│   │   │   └── bedrock.py
│   │   └── main.py
│   └── tests/
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── sample_data/
│   └── university_docs/
├── docs/
│   ├── architecture.md
│   └── temporary-aws-deployment.md
├── .env.example
├── .gitignore
└── pyproject.toml
```

## Run locally

### Prerequisites

- Python 3.12 or newer.
- Git.
- AWS CLI configured with credentials that can access the configured Bedrock Knowledge Base and Nova Lite model.
- Access to the AWS Region and model configured for the project.

### 1. Clone the repository

```powershell
git clone https://github.com/PranayChalumuri/CampusIQ-RAG-University-Assistant.git
cd CampusIQ-RAG-University-Assistant
```

If you are using the development branch containing the latest implementation, check out `campusiq-local-sync`:

```powershell
git checkout campusiq-local-sync
```

### 2. Create and activate a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -e ".[dev]"
```

### 4. Configure environment variables

Copy the example file:

```powershell
Copy-Item .env.example .env
```

Set `BEDROCK_KNOWLEDGE_BASE_ID` in your local `.env` to the ID of your Knowledge Base. Keep `.env` private; it is excluded from Git.

The default example uses the AWS CLI profile `campusiq` and Region `us-east-1`. Change these values if your own AWS configuration differs.

Authenticate the profile using your approved AWS CLI login method, then verify the identity:

```powershell
aws sts get-caller-identity --profile campusiq
```

### 5. Start the API and frontend

From the repository root, with the virtual environment active:

```powershell
python -m uvicorn app.main:app --reload --app-dir backend
```

Open the local application:

- **Chat interface:** http://127.0.0.1:8000/ui/
- **API documentation:** http://127.0.0.1:8000/docs
- **Health check:** http://127.0.0.1:8000/api/v1/health

Keep the terminal running while using the application. The backend needs valid AWS credentials and access to the configured Bedrock resources to answer questions.

## API

### Health check

`GET /api/v1/health`

### Ask a question

`POST /api/v1/chat`

Example request:

```json
{
  "question": "What is the minimum attendance requirement for final examination eligibility?"
}
```

The response contains the question, generated answer, and retrieved source metadata.

## Example questions

- What is the minimum attendance requirement for final examinations?
- How is the final grade calculated?
- What documents are required for admission?
- What are the library borrowing rules?
- How do I repair a motorcycle engine?

The last question is outside the university-document domain and is useful for demonstrating the assistant's intended abstention behavior. Always evaluate answers against the source documents during testing.

## Tests

Run the automated tests from the repository root:

```powershell
python -m pytest
```

## Security and cost notes

- Never commit AWS access keys, secret keys, session tokens, or the local `.env` file.
- Use short-lived credentials or an appropriately scoped IAM identity.
- Do not upload real student records or confidential university information to a demonstration knowledge base.
- The sample Northbridge University content is fictional.
- AWS resources such as S3 buckets, Knowledge Bases, vector storage, and model inference may incur charges. Review the resources and billing in your AWS account.

## Current scope and future improvements

The current implementation demonstrates local chat, Knowledge Base retrieval, and Nova Lite answer generation. Features such as Bedrock Guardrails, conversation persistence, authentication, deployment, richer source display, and expanded automated tests should be treated as future enhancements unless separately implemented and verified.

## Author

**Pranay Kumar Chalumuri**

- GitHub: [PranayChalumuri](https://github.com/PranayChalumuri)
- Repository: [CampusIQ — RAG-Powered University Knowledge Assistant](https://github.com/PranayChalumuri/CampusIQ-RAG-University-Assistant)
