"""Verify AWS sandbox access for Bedrock AgentCore — run on the day you join.

Confirms your AWS credentials work and that your sandbox role can reach
Amazon Bedrock in the assigned Region. Run this only after your instructor
has handed out your team's team-XX.env file; it cannot be completed ahead
of time. See README.md for how to load team-XX.env on macOS, Windows, and
Linux before running this script.

Run locally with:

    python3 verify_aws_setup.py
"""
import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent / ".env")


def check_credentials(boto3_module, region):
    from botocore.exceptions import ClientError, NoCredentialsError

    sts = boto3_module.client("sts", region_name=region)
    try:
        identity = sts.get_caller_identity()
    except NoCredentialsError as exc:
        raise SystemExit(
            "CREDENTIALS_MISSING: load your team-XX.env file first (see README.md), "
            "or run `aws configure` with the sandbox keys your instructor provided"
        ) from exc
    except ClientError as exc:
        raise SystemExit(f"CREDENTIALS_INVALID: {exc}") from exc

    print(f"Credentials OK: account={identity['Account']} arn={identity['Arn']}")


def check_bedrock_access(boto3_module, region):
    from botocore.exceptions import ClientError

    bedrock = boto3_module.client("bedrock", region_name=region)
    try:
        response = bedrock.list_foundation_models(byProvider="Amazon")
    except ClientError as exc:
        raise SystemExit(
            "BEDROCK_ACCESS_DENIED: confirm the sandbox role has "
            f"bedrock:ListFoundationModels in {region}: {exc}"
        ) from exc

    model_count = len(response.get("modelSummaries", []))
    if model_count == 0:
        raise SystemExit(f"BEDROCK_NO_MODELS: no Amazon foundation models listed in {region}")
    print(f"Bedrock OK: {model_count} Amazon foundation model(s) visible in {region}")


def main():
    import boto3

    # team-XX.env sets AWS_DEFAULT_REGION, not AWS_REGION — check both so the
    # sourced team file works without any extra .env edits.
    region = os.environ.get("AWS_REGION") or os.environ.get("AWS_DEFAULT_REGION", "us-east-1")
    check_credentials(boto3, region)
    check_bedrock_access(boto3, region)
    print(f"\nAWS_SETUP_VERIFIED region={region}")


if __name__ == "__main__":
    main()
