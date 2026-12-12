# CampusIQ Architecture

## Deployment model

The web frontend and Python/FastAPI backend run on the developer's local computer. The application calls Amazon S3 and Amazon Bedrock APIs. CampusIQ is not hosted on EC2, containers, a load balancer, or another AWS compute platform.

## Confirmed request lifecycle

1. A student submits a question through the local chatbot interface.
2. FastAPI validates the question and conversation identifier.
3. The backend calls Amazon Bedrock Knowledge Bases to retrieve relevant passages and generate a grounded response.
4. The Knowledge Base retrieves indexed content from the configured vector store.
5. Amazon Nova Lite generates the answer using the retrieved context.
6. The backend returns the answer, source citations, and conversation information to the frontend.
7. If the available evidence does not support an answer, CampusIQ clearly abstains instead of inventing a university policy.

## AWS document ingestion lifecycle

1. Fictional university source documents are stored in an Amazon S3 bucket.
2. Amazon Bedrock Knowledge Bases connects to the S3 data source.
3. The Knowledge Base parses and chunks documents.
4. Amazon Titan Text Embeddings V2 creates vector embeddings.
5. Amazon Bedrock stores and indexes the vectors in Amazon S3 Vectors.
6. After a data-source sync completes, the indexed content is available for retrieval.

## Architecture components

| Component | Responsibility |
|---|---|
| Local web frontend | Student chat interface, conversation display, and citation links |
| Python + FastAPI | Local API, request validation, conversation handling, and AWS API calls |
| Amazon S3 | Source university documents |
| Amazon Bedrock Knowledge Bases | Managed document ingestion, chunking, indexing, and retrieval |
| Amazon Titan Text Embeddings V2 | Embedding model for document and query representations |
| Amazon S3 Vectors | Vector bucket and index used by the Knowledge Base |
| Amazon Nova Lite | Grounded answer generation |
| Bedrock Converse API | Model conversation API where direct model interaction is needed |
| Bedrock Guardrails | Optional safety controls for input and generated output |
| GitHub + GitHub Actions | Version control, documentation, and automated tests |
| Pytest | Backend and application tests |
| Strands Agents SDK | Optional future extension; not required for the initial RAG workflow |

## Initial regional plan

- Primary service region: Asia Pacific (Mumbai), `ap-south-1`.
- Embedding model: `amazon.titan-embed-text-v2:0`.
- Generation model: Amazon Nova Lite, `amazon.nova-lite-v1:0`.
- Nova Lite from Mumbai may require the APAC inference profile `apac.amazon.nova-lite-v1:0`. Cross-Region inference can route requests to other APAC Regions.
- Vector store: Amazon S3 Vectors, after confirming that the Bedrock Knowledge Bases console offers the option in the selected account and region.

Model and service availability, model access, quotas, IAM permissions, and current pricing must be checked in the target AWS account before provisioning. Cross-Region inference has data-residency implications; this project initially uses fictional test documents only.

## Trust and data boundaries

- The initial document collection is fictional and created only for RAG evaluation.
- Do not upload real student records or confidential university information.
- Answers must be grounded in retrieved passages.
- Citations must preserve source document metadata returned by the Knowledge Base.
- Unsupported questions must produce a clear abstention.
- AWS credentials must be provided securely at runtime and never committed to Git.
