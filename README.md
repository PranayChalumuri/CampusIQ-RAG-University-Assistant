# CampusIQ — RAG-Powered University Knowledge Assistant

CampusIQ is a student-facing university knowledge assistant designed to answer questions from an approved collection of university documents. It aims to provide grounded responses with source references rather than inventing policies or deadlines.

> **Project status:** Repository foundation. The initial FastAPI scaffold and local tests are the first implementation milestone. Document ingestion, retrieval, model integration, frontend, and AWS deployment will be added and verified in later milestones.

## Goals

- Answer student questions using university-provided documents.
- Retrieve relevant passages and show source citations.
- Support multi-turn conversations.
- Clearly say when the available documents do not support an answer.
- Keep the core application testable locally before connecting paid cloud services.

## Planned architecture

1. **Document source:** approved PDF, DOCX, and text documents.
2. **Storage and ingestion:** Amazon S3 with a repeatable ingestion workflow.
3. **Retrieval:** Amazon Bedrock Knowledge Bases or a region/account-compatible vector backend.
4. **Generation:** Amazon Bedrock Converse API using an available model.
5. **API:** Python and FastAPI.
6. **Safety:** grounded-answer instructions, input validation, and optional Bedrock Guardrails.
7. **Delivery:** a student-facing web interface and an AWS deployment.

The final AWS services, model, vector backend, and region will be selected after checking availability and estimated cost in the target AWS account. This is a learning and portfolio project: the intended workflow is to deploy temporarily for testing or interview demonstrations, then stop or remove chargeable resources while keeping the source code and evidence in GitHub.

## Repository layout

\`\`\`text
.
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── schemas/
│   │   └── services/
│   └── tests/
├── docs/
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
\`\`\`

## Local development

Requirements: Python 3.12+

Create and activate a virtual environment:

\`\`\`bash
python -m venv .venv
\`\`\`

Windows PowerShell:

\`\`\`powershell
.venv\Scripts\Activate.ps1
\`\`\`

macOS/Linux:

\`\`\`bash
source .venv/bin/activate
\`\`\`

Install the project:

\`\`\`bash
pip install -e ".[dev]"
\`\`\`

Run the API from the repository root:

\`\`\`bash
uvicorn app.main:app --app-dir backend --reload
\`\`\`

Open the interactive API docs at http://127.0.0.1:8000/docs.

Run tests:

\`\`\`bash
pytest
\`\`\`

## Configuration and security

Copy .env.example to .env and adjust values for your environment. Never commit .env, AWS credentials, access keys, tokens, university-private documents, or student personal information.

The application will support a local development mode before AWS integration is enabled.

## Development milestones

- [x] Create GitHub repository
- [ ] Add FastAPI application foundation and health endpoint
- [ ] Define document ingestion and metadata format
- [ ] Implement retrieval abstraction and source citations
- [ ] Integrate Amazon Bedrock and multi-turn chat
- [ ] Add guardrails and unsupported-question handling
- [ ] Build the student-facing frontend
- [ ] Add automated tests and GitHub Actions
- [ ] Select an AWS architecture suitable for temporary deployment and deploy to the new account
- [ ] Capture demonstration evidence, then stop or remove chargeable resources
- [ ] Document architecture, setup, testing, and deployment evidence

## Responsible use

CampusIQ is a project prototype. It must not be treated as an authoritative source for university decisions until its document collection, retrieval quality, citations, and operational behavior have been validated by the institution.
