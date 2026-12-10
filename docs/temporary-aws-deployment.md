# Temporary AWS Deployment and Cost Controls

CampusIQ is intended as a learning and portfolio demonstration project, not a continuously running production service.

## Demonstration lifecycle

1. Develop and test the application locally.
2. Check service, model, and vector backend availability in the selected AWS region.
3. Review current AWS pricing and the resources that the deployment will create.
4. Deploy only the components needed for the demonstration.
5. Test document ingestion, retrieval, answer grounding, and citations.
6. Capture screenshots, logs with sensitive values removed, and architecture evidence.
7. Stop or delete chargeable resources when the demonstration is complete.
8. Keep source code, test results, diagrams, and setup instructions in GitHub.

## Important cost notes

- "One-time deployment" does not automatically mean "one-time charge." Some resources bill while they exist, while others bill per request, storage, or data transfer.
- Stopping a compute instance may not stop charges for attached storage, public IPv4 addresses, load balancers, NAT gateways, vector stores, or other managed resources.
- Model inference and embedding requests can incur usage charges.
- Before deployment, inspect the current pricing for every selected service and confirm the cleanup procedure.
- Do not create infrastructure until the target AWS account and region are verified.

## Security checklist

- Use IAM roles and temporary credentials where possible.
- Never commit AWS access keys, secret keys, session tokens, or account-specific secrets.
- Do not upload confidential university records or student personal information.
- Keep the .env file out of Git.
- Remove or redact sensitive identifiers from screenshots and logs.

## Cleanup checklist

After the demo, verify the resources in the AWS console and remove what is no longer needed. Check related services and dependencies rather than assuming deleting one stack removes every billable resource. Retain only the GitHub source and non-sensitive project evidence.
