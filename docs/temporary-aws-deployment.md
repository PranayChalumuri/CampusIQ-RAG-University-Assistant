# Local Application Run and AWS Resource Cost Notes

CampusIQ's frontend and FastAPI backend run locally on the developer's computer. The project does not require an AWS-hosted website, EC2 instance, container service, load balancer, or production deployment.

## Local demonstration lifecycle

1. Configure the required AWS services in the selected region.
2. Upload the fictional university documents to the S3 data-source bucket.
3. Run a Knowledge Base data-source sync and verify ingestion.
4. Configure local AWS authentication with least-privilege permissions.
5. Start the FastAPI backend and frontend locally.
6. Ask test questions and verify retrieval, answer grounding, citations, and abstention behavior.
7. Capture screenshots, test results, and architecture evidence.
8. Keep source code and non-sensitive evidence in GitHub.

## Cost considerations

Running the local application does not itself create AWS compute-hosting charges. However, the AWS services it calls can still incur charges.

- Nova Lite inference is usage-based; requests and generated tokens can incur charges.
- Titan embedding requests during ingestion can incur charges.
- Amazon S3 source-document storage can incur storage charges.
- S3 Vectors and the selected Knowledge Base configuration may have storage, request, or other service charges.
- A managed vector store or other provisioned resources may continue to incur charges even when the local chatbot is closed.
- A Knowledge Base does not automatically become free or stop billing when it is idle.

Before leaving resources provisioned, review the current pricing for the exact Knowledge Base and vector-store configuration. Decide whether to retain or delete resources based on those actual charges. Do not assume that stopping the local application stops all AWS charges.

## Security checklist

- Use IAM roles when running on AWS; for local development use a secure profile or short-lived credentials.
- Never commit AWS access keys, secret keys, session tokens, or account-specific secrets.
- Do not upload confidential university records or student personal information.
- Keep the local .env file out of Git.
- Redact account IDs, resource identifiers, and sensitive values from public screenshots where appropriate.

## What remains in GitHub

- Application source code and tests.
- Fictional sample university documents.
- Architecture and setup documentation.
- Non-sensitive screenshots and test evidence.
- No AWS credentials or confidential source documents.
