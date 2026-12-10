# CampusIQ Architecture (Initial Design)

## Request lifecycle

1. A student submits a question through the web interface.
2. The API validates the request and conversation context.
3. The retrieval layer searches approved university content.
4. The generation layer receives the question and retrieved passages.
5. The API returns an answer with source metadata.
6. If the retrieved evidence is insufficient, the assistant returns a clear abstention instead of inventing a policy.

## Planned components

| Component | Planned responsibility |
|---|---|
| Web client | Student chat experience and source display |
| FastAPI | Request validation and application API |
| Ingestion pipeline | Extract, normalize, chunk, and tag university documents |
| Object storage | Store source documents |
| Retrieval service | Find relevant passages and metadata |
| LLM service | Generate answers grounded in retrieved passages |
| Safety layer | Validate inputs and constrain unsupported answers |

## Cloud design decisions still open

The AWS region, Bedrock model, Knowledge Bases availability, vector storage option, hosting service, and network design must be verified against the target account and a cost estimate before provisioning.

## Trust and data boundaries

- Only documents approved for this prototype should be ingested.
- Every factual answer should be traceable to retrieved source material.
- Do not upload student records or other personal/confidential information.
- Credentials must be supplied through secure runtime identity mechanisms, never committed to Git.
