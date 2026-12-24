# CampusIQ AWS Lambda CI/CD setup

The GitHub Actions workflow is `.github/workflows/campusiq-deploy.yml`. It runs tests, builds a Lambda ZIP, authenticates to AWS with GitHub OIDC, deploys the function, creates a public Function URL if one does not exist, and checks `/api/v1/health`.

## GitHub repository variables

Add these under **Settings → Secrets and variables → Actions → Variables**:

| Variable | Value |
|---|---|
| `AWS_REGION` | The region containing the existing CampusIQ Knowledge Base (previous project configuration indicated `us-east-1`; verify it) |
| `LAMBDA_FUNCTION_NAME` | `campusiq-api` |
| `AWS_DEPLOY_ROLE_ARN` | ARN of the GitHub OIDC deployment role created below |
| `LAMBDA_EXECUTION_ROLE_ARN` | ARN of the Lambda execution role created below |
| `BEDROCK_KNOWLEDGE_BASE_ID` | Verified existing CampusIQ Knowledge Base ID |
| `BEDROCK_MODEL_ID` | `amazon.nova-lite-v1:0` (if enabled in that region/account) |

These are resource identifiers, not credentials. Do not add AWS access keys. The workflow uses short-lived OIDC credentials.

## 1. Create the GitHub OIDC provider (once per AWS account)

In IAM → Identity providers, add provider:
- Provider type: OpenID Connect
- Provider URL: `https://token.actions.githubusercontent.com`
- Audience: `sts.amazonaws.com`

If it already exists, reuse it.

## 2. Create the GitHub deployment role

Create an IAM role with trusted entity **Web identity**, identity provider `token.actions.githubusercontent.com`, audience `sts.amazonaws.com`.

Restrict the trust policy to this repository and deployment branch. Replace OWNER/REPO with the repository name if needed:

```json
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Principal": {
      "Federated": "arn:aws:iam::ACCOUNT_ID:oidc-provider/token.actions.githubusercontent.com"
    },
    "Action": "sts:AssumeRoleWithWebIdentity",
    "Condition": {
      "StringEquals": {
        "token.actions.githubusercontent.com:aud": "sts.amazonaws.com",
        "token.actions.githubusercontent.com:sub": "repo:PranayChalumuri/CampusIQ-RAG-University-Assistant:ref:refs/heads/campusiq-local-sync"
      }
    }
  }]
}
```

Attach a deployment policy that permits:
- `lambda:GetFunction`, `lambda:CreateFunction`, `lambda:UpdateFunctionCode`, `lambda:UpdateFunctionConfiguration`, `lambda:GetFunctionUrlConfig`, `lambda:CreateFunctionUrlConfig`, and `lambda:AddPermission`. AWS CLI wait commands do not require an IAM `lambda:Waiter` action.
- `iam:PassRole` only for the CampusIQ Lambda execution role.

For initial setup, `lambda:CreateFunction` may require resource `*`; scope update and Function URL actions to the CampusIQ function ARN where supported. Do not grant administrator access.

## 3. Create the Lambda execution role

Trusted entity: **AWS service → Lambda**.

Attach basic CloudWatch logging permissions (for example, AWSLambdaBasicExecutionRole). Add an inline policy allowing only:
- `bedrock:Retrieve` on the existing Knowledge Base ARN in the verified region/account.
- `bedrock:InvokeModel` on the Nova Lite model ARN in that region.

If the Knowledge Base's backing vector store or data source requires additional permissions, those belong to the Bedrock service role, not automatically to this Lambda role. Do not broaden Lambda permissions without checking the actual error.

## 4. Configure GitHub variables and deploy

After the roles exist, add the six repository variables above. Open **Actions → CampusIQ CI/CD → Run workflow** and select `campusiq-local-sync`, or push a commit to that branch.

The workflow creates or updates a Python 3.12 Lambda function named `campusiq-api`, with 512 MB memory and a 60-second timeout. It creates a public Function URL (`AuthType=NONE`) if one is absent.

## Public endpoint warning

An unauthenticated Function URL is public internet access. Anyone who obtains it can invoke the RAG endpoint and potentially generate Bedrock charges. For a portfolio demo, use a restrictive Lambda concurrency limit/budget alert where appropriate, monitor CloudWatch and Bedrock usage, and disable the Function URL or remove its public policy when the demo is no longer needed. Do not assume Lambda Free Tier makes Bedrock inference free.

## Important current limitations

- The workflow cannot create the IAM OIDC provider or IAM roles automatically; those are one-time account-level setup steps.
- The existing Knowledge Base ID and region must be verified before configuring variables.
- The workflow does not create or replace the Knowledge Base, S3 bucket, vector store, or Bedrock service role.
- The deployment job is skipped for pull requests; PRs run tests and package validation only.
