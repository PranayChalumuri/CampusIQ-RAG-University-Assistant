# CampusIQ — RAG-Powered University Knowledge Assistant

CampusIQ is a student-facing university knowledge assistant that answers questions using a curated collection of university documents. Its purpose is to demonstrate Retrieval-Augmented Generation (RAG), grounded LLM responses, source citations, and safe handling of questions that the documents cannot answer.

> **Project mode:** The frontend and FastAPI backend run locally. Amazon S3 and Amazon Bedrock provide managed document storage, retrieval, embeddings, and model inference. We are not hosting the chatbot website or backend on EC2 or another AWS compute service.

## Confirmed architecture

1. **Frontend:** Local student-facing chatbot interface.
2. **Backend:** Python and FastAPI, running locally.
3. **Document source:** Fictional university policy and student-service documents for testing; approved real documents can be substituted later.
4. **Object storage:** Amazon S3 stores source documents.
5. **RAG retrieval:** Amazon Bedrock Knowledge Bases handles ingestion, chunking, indexing, and retrieval.
6. **Embeddings:** Amazon Titan Text Embeddings V2 (`amazon.titan-embed-text-v2:0`).
7. **Vector store:** Amazon S3 Vectors, subject to final account/region console validation.
8. **LLM:** Amazon Nova Lite (`amazon.nova-lite-v1:0`) through the Bedrock Converse API / Knowledge Bases RetrieveAndGenerate flow.
9. **Region plan:** Start with Asia Pacific (Mumbai), `ap-south-1`. Nova Lite may require the APAC inference profile (`apac.amazon.nova-lite-v1:0`) from this source Region. Cross-Region inference can route requests to other APAC Regions; do not use confidential university data for this fictional learning dataset.
10. **Safety:** Grounded-answer instructions, explicit abstention when sources do not support an answer, and Amazon Bedrock Guardrails.
11. **Conversation:** Multi-turn chat with conversation context managed by the application.
12. **Optional extension:** Strands Agents SDK only after the core RAG workflow is working; it is not required for the initial chatbot.

The exact Knowledge Base configuration, vector-store availability, model access, and inference profile must be verified in the target AWS account before creating chargeable resources.

## Repository structure

```text
backend/
  app/
    api/routes/
  tests/
docs/
  architecture.md
  temporary-aws-deployment.md
sample_data/
  university_docs/
```

## Development approach

- Keep application development and execution local.
- Connect to real AWS Bedrock and the configured Knowledge Base from the local backend.
- Store source code, fictional test documents, tests, architecture notes, and demonstration evidence in GitHub.
- Do not deploy the chatbot website/backend to AWS compute.
- Review ongoing storage/vector-store charges before leaving AWS resources provisioned.

## Development milestones

- [x] Create GitHub repository.
- [x] Add initial FastAPI application and health endpoint.
- [ ] Finalize fictional university test-document set.
- [ ] Configure S3 document bucket and upload sample documents.
- [ ] Create Bedrock Knowledge Base with Titan Text Embeddings V2 and S3 Vectors.
- [ ] Sync documents and verify ingestion.
- [ ] Implement Knowledge Base retrieval and source citations in FastAPI.
- [ ] Integrate Nova Lite generation and multi-turn chat.
- [ ] Add grounded-answer behavior and Bedrock Guardrails.
- [ ] Build local chatbot frontend.
- [ ] Add automated tests and GitHub Actions.
- [ ] Capture screenshots, architecture diagram, and interview demonstration guide.

## Local development

Python 3.12 or newer is required.

Install the project and development dependencies:

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

pip install -e ".[dev]"
uvicorn app.main:app --reload --app-dir backend
```

The API health endpoint is `/api/v1/health`.

## Security

- Never commit AWS access keys, secret keys, session tokens, or real student records.
- Use an IAM role or short-lived AWS credentials with least-privilege permissions.
- Keep local configuration in `.env`; commit only `.env.example`.
- The sample university and all sample policies are fictional and intended only for testing.
