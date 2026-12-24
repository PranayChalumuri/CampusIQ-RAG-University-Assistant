# CampusIQ — RAG-Powered University Knowledge Assistant

<p align="center">
  <strong>An AWS-hosted, retrieval-grounded university assistant built with FastAPI, Amazon Bedrock, and an automated GitHub Actions deployment pipeline.</strong>
</p>

<p align="center">
  <a href="https://v3x3wgt5ynrxooyvgxh6yqjxri0lqnfv.lambda-url.us-east-1.on.aws/ui/">
    <img src="https://img.shields.io/badge/🚀_LIVE_DEMO-Open_CampusIQ-2563EB?style=for-the-badge" alt="Open CampusIQ live demo">
  </a>
  <a href="https://github.com/PranayChalumuri/CampusIQ-RAG-University-Assistant">
    <img src="https://img.shields.io/badge/GitHub-Source_Code-181717?style=for-the-badge&logo=github" alt="GitHub source code">
  </a>
  <a href="https://v3x3wgt5ynrxooyvgxh6yqjxri0lqnfv.lambda-url.us-east-1.on.aws/docs">
    <img src="https://img.shields.io/badge/API-FastAPI_Docs-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI API documentation">
  </a>
</p>

CampusIQ is a Retrieval-Augmented Generation (RAG) application that helps students ask questions about university information in natural language. It retrieves relevant passages from a university knowledge base and uses Amazon Nova Lite to formulate an answer grounded in those passages.

The project demonstrates the end-to-end engineering workflow: document ingestion, managed retrieval, model inference, API development, frontend integration, automated testing, packaging, and deployment to AWS using GitHub Actions with OpenID Connect (OIDC).

> **Demo data:** The knowledge base uses fictional Northbridge University documents. It is a technical demonstration, not an official university service. Do not submit personal, confidential, or sensitive information.

## Live application

**[Open the CampusIQ chatbot →](https://v3x3wgt5ynrxooyvgxh6yqjxri0lqnfv.lambda-url.us-east-1.on.aws/ui/)**

| Resource | Link |
|---|---|
| Chat application | [Open live chatbot](https://v3x3wgt5ynrxooyvgxh6yqjxri0lqnfv.lambda-url.us-east-1.on.aws/ui/) |
| API documentation | [FastAPI Swagger UI](https://v3x3wgt5ynrxooyvgxh6yqjxri0lqnfv.lambda-url.us-east-1.on.aws/docs) |
| API health check | [Health endpoint](https://v3x3wgt5ynrxooyvgxh6yqjxri0lqnfv.lambda-url.us-east-1.on.aws/api/v1/health) |
| Source repository | [GitHub repository](https://github.com/PranayChalumuri/CampusIQ-RAG-University-Assistant) |

The demo is hosted through an AWS Lambda Function URL. Availability depends on the AWS resources and deployment remaining active. The public demo endpoint does not provide user authentication; use fictional test questions only.

## What the application does

1. A student enters a question in the browser-based chat interface.
2. The frontend sends the question to the FastAPI chat endpoint.
3. FastAPI validates the request and invokes Amazon Bedrock Knowledge Bases.
4. The Knowledge Base retrieves relevant passages from the indexed university documents.
5. The backend passes the retrieved context and question to Amazon Nova Lite through the Bedrock Converse API.
6. The generated answer and retrieved source metadata are returned to the frontend.
7. If relevant context is unavailable, the application returns a clear fallback rather than fabricating a university policy.

The retrieval and generation stages are intentionally separate: the application calls the Knowledge Bases **Retrieve** operation and then the model **Converse** operation. It does not use the combined `RetrieveAndGenerate` API.

## System architecture

```text
                         STUDENT / RECRUITER
                                  |
                                  v
                      AWS Lambda Function URL
                                  |
                                  v
                    +--------------------------+
                    |       FastAPI App        |
                    |       Mangum Adapter     |
                    +--------------------------+
                         |                |
                GET /ui/*                 | POST /api/v1/chat
                         |                |
                         v                v
                +----------------+  +----------------------+
                | Static frontend|  | Chat API / validation|
                | HTML / CSS / JS|  +----------------------+
                +----------------+             |
                                               v
                                  +--------------------------+
                                  | Amazon Bedrock Knowledge |
                                  | Bases - Retrieve         |
                                  +--------------------------+
                                               |
                                               v
                                  +--------------------------+
                                  | Retrieved document       |
                                  | passages and metadata    |
                                  +--------------------------+
                                               |
                                               v
                                  +--------------------------+
                                  | Amazon Bedrock Converse |
                                  | Amazon Nova Lite         |
                                  +--------------------------+
                                               |
                                               v
                                  Grounded answer + sources
                                               |
                                               v
                                         Browser UI


        DOCUMENT INGESTION (separate managed AWS workflow)

        University documents
                 |
                 v
             Amazon S3
                 |
                 v
        Bedrock Knowledge Base
          (parse and chunk)
                 |
                 v
      Titan Text Embeddings V2
                 |
                 v
       Amazon S3 Vectors index
                 |
                 v
        Available for retrieval
```

### Why the frontend and backend share one Lambda deployment

The deployment package contains both the Python application and the static frontend assets:

- FastAPI exposes the API routes under `/api/v1`.
- FastAPI serves the packaged frontend under `/ui` using `StaticFiles`.
- Mangum adapts the ASGI application so it can run in AWS Lambda.
- The Lambda Function URL provides a single HTTPS entry point for both the website and API.

This keeps the demonstration deployment compact: there is no separate EC2 web server or mandatory S3/CloudFront frontend hosting layer. A larger production system could separate static asset delivery through S3 and CloudFront, introduce API Gateway, authentication, observability, and additional scaling controls according to workload and security requirements.

## AWS services and implementation

| Layer | Technology | Responsibility |
|---|---|---|
| Web interface | HTML, CSS, JavaScript | Chat interface and rendering answers |
| API | Python 3.12, FastAPI | HTTP routes, request validation, application logic |
| Lambda adapter | Mangum | ASGI-to-Lambda event integration |
| Compute | AWS Lambda | Runs the packaged frontend-serving API application |
| Public entry point | Lambda Function URL | HTTPS access to the application and API |
| Document storage | Amazon S3 | Stores source university documents |
| RAG retrieval | Amazon Bedrock Knowledge Bases | Managed ingestion and semantic retrieval |
| Embeddings | Amazon Titan Text Embeddings V2 | Converts document content into vector representations |
| Vector storage | Amazon S3 Vectors | Stores and indexes vector embeddings |
| LLM inference | Amazon Nova Lite | Generates answers from retrieved context |
| Model API | Amazon Bedrock Converse | Sends context and question to the generation model |
| Identity for deployment | GitHub Actions OIDC + AWS IAM | Short-lived role assumption for CI/CD |
| CI/CD | GitHub Actions | Tests, packages, and deploys the application |
| Testing | Pytest | Automated backend test execution |

**Deployment configuration:** Python 3.12 Lambda runtime, 512 MB configured memory, 60-second timeout, and AWS Region `us-east-1`. The Knowledge Base ID and model ID are supplied through deployment configuration rather than embedded in source code.

## CI/CD and deployment workflow

The repository includes a GitHub Actions workflow at `.github/workflows/campusiq-deploy.yml`.

```text
Developer pushes to campusiq-local-sync
                  |
                  v
          GitHub Actions starts
                  |
                  v
       Set up Python 3.12 environment
                  |
                  v
        Install application dependencies
                  |
                  v
             Run Pytest
                  |
                  v
       Package backend + frontend assets
                  |
                  v
          Upload build artifact
                  |
                  v
      GitHub Actions requests AWS identity
                  |
                  v
       AWS IAM validates GitHub OIDC
                  |
                  v
       Assume deployment IAM role
                  |
                  v
      Create / update AWS Lambda function
                  |
                  v
       Verify deployed API health endpoint
                  |
                  v
              Deployment complete
```

### CI/CD design choices

- **Automated validation:** the workflow installs the project and development dependencies and runs Pytest before deployment.
- **Repeatable packaging:** the backend dependencies and frontend directory are assembled into a Lambda-compatible ZIP artifact.
- **OIDC-based AWS access:** GitHub Actions obtains short-lived AWS credentials by assuming an IAM role. Long-lived AWS access keys are not stored in GitHub repository secrets for this deployment flow.
- **Separated permissions:** the GitHub deployment role performs deployment operations; the Lambda execution role grants the running application the Bedrock permissions it needs.
- **Deployment verification:** the workflow checks the deployed health endpoint before reporting success.
- **Pull-request behavior:** the test-and-build job runs for pull requests; the deployment job is skipped for pull-request events.
- **Manual deployment:** the workflow also supports `workflow_dispatch`.

The workflow is configured to run on pushes and pull requests targeting `campusiq-local-sync`. Review the workflow file and repository configuration for the exact deployment settings.

## API reference

Base URL:

```text
https://v3x3wgt5ynrxooyvgxh6yqjxri0lqnfv.lambda-url.us-east-1.on.aws
```

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Basic API service information |
| GET | `/api/v1/health` | Health check |
| POST | `/api/v1/chat` | Ask a question using RAG |
| GET | `/docs` | Interactive OpenAPI / Swagger documentation |
| GET | `/ui/` | Web chat frontend |

### Example chat request

```http
POST /api/v1/chat
Content-Type: application/json
```

```json
{
  "question": "What is the minimum attendance requirement for final examination eligibility?"
}
```

The response includes the submitted question, generated answer, and source metadata returned by retrieval.

## Repository structure

```text
CampusIQ-RAG-University-Assistant/
├── .github/
│   └── workflows/
│       └── campusiq-deploy.yml
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   │       ├── chat.py
│   │   │       └── health.py
│   │   ├── services/
│   │   │   └── bedrock.py
│   │   └── main.py
│   └── tests/
├── docs/
│   ├── architecture.md
│   ├── aws-github-oidc-setup.md
│   └── temporary-aws-deployment.md
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── sample_data/
│   └── university_docs/
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

## Run locally

### Prerequisites

- Python 3.12 or newer
- Git
- AWS CLI
- AWS identity with permission to retrieve from the configured Bedrock Knowledge Base and invoke the configured model

### 1. Clone the repository

```powershell
git clone https://github.com/PranayChalumuri/CampusIQ-RAG-University-Assistant.git
cd CampusIQ-RAG-University-Assistant
git checkout campusiq-local-sync
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### 4. Configure environment variables

```powershell
Copy-Item .env.example .env
```

Set the following values in your local `.env` file:

| Variable | Purpose |
|---|---|
| `AWS_REGION` | AWS Region containing the Bedrock resources |
| `BEDROCK_KNOWLEDGE_BASE_ID` | ID of the Bedrock Knowledge Base |
| `BEDROCK_MODEL_ID` | Model ID used for answer generation |

Authenticate AWS CLI using your approved method and verify the active identity:

```powershell
aws sts get-caller-identity
```

The application uses the standard Boto3 credential provider chain. Do not hard-code access keys or commit your `.env` file.

### 5. Run the application

From the repository root:

```powershell
python -m uvicorn app.main:app --reload --app-dir backend
```

Open:

- Chat interface: http://127.0.0.1:8000/ui/
- API documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/api/v1/health

## Testing

Run the automated test suite:

```powershell
python -m pytest
```

The CI workflow runs the test suite before creating the deployment artifact. The current automated tests are a starting point; broader integration, retrieval-quality, load, and security tests are valuable next steps.

## Security, reliability, and operational considerations

This repository demonstrates a cloud deployment pattern; it should not be represented as a fully hardened enterprise production service. Before using a similar architecture for real student or institutional workloads, add and validate controls such as:

- User authentication and authorization; the current public Function URL is unauthenticated.
- Rate limiting, abuse prevention, and request quotas.
- Appropriate API protection, such as API Gateway and AWS WAF where justified.
- Secrets management and least-privilege IAM policies.
- Structured application logs, metrics, tracing, alarms, and operational dashboards.
- Retrieval evaluation, answer-quality tests, and monitoring for unsupported answers.
- Data governance, retention policies, encryption, and privacy reviews.
- Load testing, concurrency planning, timeout handling, and cost monitoring.
- A review of cross-Region model inference and data-residency requirements where applicable.

The current sample knowledge base contains fictional Northbridge University content. Do not upload real student records or confidential institutional data into the demo environment.

## Known scope and future engineering improvements

The current implementation focuses on the core RAG request lifecycle and a working AWS deployment. Potential next improvements include:

- Authentication and role-based access.
- Conversation persistence and session management.
- Richer citation presentation and source previews.
- Bedrock Guardrails and additional input/output safety checks.
- Expanded unit, integration, and end-to-end tests.
- Retrieval evaluation datasets and regression testing.
- Observability dashboards, alarms, and structured request tracing.
- Infrastructure as Code for repeatable AWS environment provisioning.
- Separate S3 + CloudFront frontend delivery if traffic and caching requirements justify it.

These are improvement areas, not claims that the features are already implemented.

## Documentation

- [Architecture and request lifecycle](docs/architecture.md)
- [AWS GitHub OIDC setup](docs/aws-github-oidc-setup.md)
- [Deployment and AWS cost notes](docs/temporary-aws-deployment.md)

## Author

**Pranay Kumar Chalumuri**

- GitHub: [@PranayChalumuri](https://github.com/PranayChalumuri)
- Project: [CampusIQ — RAG-Powered University Knowledge Assistant](https://github.com/PranayChalumuri/CampusIQ-RAG-University-Assistant)
