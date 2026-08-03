#!/usr/bin/env python3
"""
Provision sandbox environments for the Bedrock AgentCore course.

Creates:
  - S3 bucket for agent code artifacts
  - IAM execution role (assumed by AgentCore Runtime)
  - IAM sandbox users (one per team) with scoped permissions
  - Access keys for each sandbox user

Outputs:
  - credentials.csv          — all team credentials in one file
  - env/team-XX.env           — per-team environment variables
  - env/team-XX-credentials.csv — per-team AWS credentials

Usage:
  python3 scripts/provision.py --teams 10 --prefix "LabAgent" --region us-east-1

Dry run (no AWS calls):
  python3 scripts/provision.py --teams 5 --dry-run
"""

import argparse
import csv
import json
import os
import sys
import textwrap
import time
import uuid
from pathlib import Path

boto3 = None
ClientError = None


def _require_boto3():
    global boto3, ClientError
    try:
        import boto3 as _boto3
        from botocore.exceptions import ClientError as _ClientError
        boto3 = _boto3
        ClientError = _ClientError
    except ImportError:
        print("boto3 is required. Install it: pip3 install boto3")
        sys.exit(1)

# ---------------------------------------------------------------------------
# Configuration defaults
# ---------------------------------------------------------------------------
DEFAULT_REGION = "us-east-1"
DEFAULT_TEAMS = 10
EXECUTION_ROLE_NAME = "AgentCoreExecutionRole"
SANDBOX_USER_PREFIX = "agentcore-student"
SANDBOX_POLICY_NAME = "AgentCoreSandboxPolicy"
EXECUTION_POLICY_NAME = "AgentCoreExecutionPolicy"


def _bucket_name(prefix: str, account_id: str, region: str) -> str:
    suffix = uuid.uuid4().hex[:8]
    return f"{prefix}-artifacts-{account_id}-{suffix}"


def _execution_role_arn(account_id: str) -> str:
    return f"arn:aws:iam::{account_id}:role/{EXECUTION_ROLE_NAME}"


def _user_name(team_num: int) -> str:
    return f"{SANDBOX_USER_PREFIX}-team{team_num:02d}"


def _agent_name(team_prefix: str, team_num: int) -> str:
    return f"{team_prefix}-Team{team_num:02d}"


# ---------------------------------------------------------------------------
# IAM policy documents (as Python dicts)
# ---------------------------------------------------------------------------

def execution_trust_policy() -> dict:
    """Trust policy allowing AgentCore to assume the execution role."""
    return {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Principal": {"Service": "bedrock-agentcore.amazonaws.com"},
                "Action": "sts:AssumeRole",
            }
        ],
    }


def execution_permissions_policy(bucket_arn: str, region: str, account_id: str) -> dict:
    """Inline policy for the execution role — what the agent can do."""
    return {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": [
                    "bedrock:InvokeModel",
                    "bedrock:InvokeModelWithResponseStream",
                ],
                "Resource": f"arn:aws:bedrock:{region}::foundation-model/*",
            },
            {
                "Effect": "Allow",
                "Action": ["s3:GetObject", "s3:ListBucket"],
                "Resource": [bucket_arn, f"{bucket_arn}/*"],
            },
            {
                "Effect": "Allow",
                "Action": [
                    "logs:CreateLogGroup",
                    "logs:CreateLogStream",
                    "logs:PutLogEvents",
                ],
                "Resource": f"arn:aws:logs:{region}:{account_id}:*",
            },
        ],
    }


def sandbox_permissions_policy(
    execution_role_arn: str, bucket_arn: str, region: str, account_id: str
) -> dict:
    """Inline policy for sandbox users — what students can do."""
    return {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": [
                    "bedrock-agentcore-control:CreateAgentRuntime",
                    "bedrock-agentcore-control:GetAgentRuntime",
                    "bedrock-agentcore-control:ListAgentRuntimes",
                    "bedrock-agentcore-control:DeleteAgentRuntime",
                ],
                "Resource": f"arn:aws:bedrock-agentcore:{region}:{account_id}:agent-runtime/*",
            },
            {
                "Effect": "Allow",
                "Action": ["bedrock-agentcore:InvokeAgentRuntime"],
                "Resource": f"arn:aws:bedrock-agentcore:{region}:{account_id}:agent-runtime/*",
            },
            {
                "Effect": "Allow",
                "Action": ["iam:PassRole"],
                "Resource": execution_role_arn,
            },
            {
                "Effect": "Allow",
                "Action": ["s3:GetObject", "s3:ListBucket"],
                "Resource": [bucket_arn, f"{bucket_arn}/*"],
            },
            {
                "Effect": "Allow",
                "Action": [
                    "logs:DescribeLogGroups",
                    "logs:GetLogEvents",
                    "cloudwatch:GetMetricData",
                ],
                "Resource": "*",
            },
        ],
    }


# ---------------------------------------------------------------------------
# AWS operations
# ---------------------------------------------------------------------------

class Provisioner:
    def __init__(self, region: str, dry_run: bool = False):
        self.region = region
        self.dry_run = dry_run
        if dry_run:
            self.iam = None
            self.s3 = None
            self.sts = None
            self.account_id = "123456789012"
        else:
            self.iam = boto3.client("iam", region_name=region)
            self.s3 = boto3.client("s3", region_name=region)
            self.sts = boto3.client("sts", region_name=region)
            self.account_id = self.sts.get_caller_identity()["Account"]
        self._created_resources: list[dict] = []

    def _track(self, resource_type: str, identifier: str):
        self._created_resources.append({"type": resource_type, "id": identifier})

    # --- S3 ---

    def create_bucket(self, prefix: str) -> str:
        bucket = _bucket_name(prefix, self.account_id, self.region)
        if self.dry_run:
            print(f"  [DRY RUN] Would create S3 bucket: {bucket}")
            self._track("s3", bucket)
            return bucket

        if self.region == "us-east-1":
            self.s3.create_bucket(Bucket=bucket)
        else:
            self.s3.create_bucket(
                Bucket=bucket,
                CreateBucketConfiguration={"LocationConstraint": self.region},
            )
        self.s3.put_bucket_encryption(
            Bucket=bucket,
            ServerSideEncryptionConfiguration={
                "Rules": [{"ApplyServerSideEncryptionByDefault": {"SSEAlgorithm": "AES256"}}]
            },
        )
        self.s3.put_public_access_block(
            Bucket=bucket,
            PublicAccessBlockConfiguration={
                "BlockPublicAcls": True,
                "IgnorePublicAcls": True,
                "BlockPublicPolicy": True,
                "RestrictPublicBuckets": True,
            },
        )
        self._track("s3", bucket)
        print(f"  Created S3 bucket: {bucket}")
        return bucket

    def upload_placeholder_artifact(self, bucket: str, agent_name: str):
        """Upload a minimal agent.py so the runtime deployment succeeds."""
        key = f"{agent_name}/v1/agent.py"
        content = textwrap.dedent("""\
        def handler(event, context):
            return {"message": "Agent is running."}
        """)
        if self.dry_run:
            print(f"  [DRY RUN] Would upload s3://{bucket}/{key}")
            return
        self.s3.put_object(Bucket=bucket, Key=key, Body=content.encode("utf-8"))
        print(f"  Uploaded placeholder: s3://{bucket}/{key}")

    # --- IAM ---

    def create_execution_role(self) -> str:
        role_arn = _execution_role_arn(self.account_id)
        if self.dry_run:
            print(f"  [DRY RUN] Would create execution role: {role_arn}")
            self._track("iam-role", EXECUTION_ROLE_NAME)
            return role_arn

        try:
            resp = self.iam.create_role(
                RoleName=EXECUTION_ROLE_NAME,
                AssumeRolePolicyDocument=json.dumps(execution_trust_policy()),
                Description="Execution role for AgentCore Runtime — course lab",
            )
            role_arn = resp["Role"]["Arn"]
        except ClientError as e:
            if e.response["Error"]["Code"] == "EntityAlreadyExists":
                print(f"  Execution role already exists: {role_arn}")
                return role_arn
            raise

        self._track("iam-role", EXECUTION_ROLE_NAME)
        print(f"  Created execution role: {role_arn}")
        return role_arn

    def attach_execution_policy(self, bucket_arn: str):
        if self.dry_run:
            print("  [DRY RUN] Would attach execution policy")
            return

        policy_doc = execution_permissions_policy(bucket_arn, self.region, self.account_id)
        self.iam.put_role_policy(
            RoleName=EXECUTION_ROLE_NAME,
            PolicyName=EXECUTION_POLICY_NAME,
            PolicyDocument=json.dumps(policy_doc),
        )
        print(f"  Attached inline policy: {EXECUTION_POLICY_NAME}")

    def create_sandbox_users(
        self, num_teams: int, execution_role_arn: str, bucket_arn: str
    ) -> list[dict]:
        """Create IAM users and access keys. Returns list of {team_num, user_name, access_key, secret_key}."""
        policy_doc = sandbox_permissions_policy(
            execution_role_arn, bucket_arn, self.region, self.account_id
        )
        teams = []

        for t in range(1, num_teams + 1):
            user = _user_name(t)
            if self.dry_run:
                print(f"  [DRY RUN] Would create user: {user}")
                teams.append({
                    "team_num": t,
                    "user_name": user,
                    "access_key": "AKIA_DRY_RUN",
                    "secret_key": "dry-run-secret",
                })
                continue

            try:
                self.iam.create_user(UserName=user)
            except ClientError as e:
                if e.response["Error"]["Code"] == "EntityAlreadyExists":
                    print(f"  User already exists: {user} (skipping creation)")
                else:
                    raise

            self.iam.put_user_policy(
                UserName=user,
                PolicyName=SANDBOX_POLICY_NAME,
                PolicyDocument=json.dumps(policy_doc),
            )

            keys = self.iam.create_access_key(UserName=user)["AccessKey"]

            self._track("iam-user", user)
            teams.append({
                "team_num": t,
                "user_name": user,
                "access_key": keys["AccessKeyId"],
                "secret_key": keys["SecretAccessKey"],
            })
            print(f"  Created sandbox user: {user}")

        return teams

    # --- Output ---

    def write_outputs(
        self, teams: list[dict], bucket: str, execution_role_arn: str, team_prefix: str
    ):
        out_dir = Path("env")
        out_dir.mkdir(exist_ok=True)

        # Per-team .env file
        for t in teams:
            env_path = out_dir / f"team-{t['team_num']:02d}.env"
            agent = _agent_name(team_prefix, t["team_num"])
            content = textwrap.dedent(f"""\
            # Team {t['team_num']:02d} — Bedrock AgentCore Lab
            export AWS_ACCESS_KEY_ID={t['access_key']}
            export AWS_SECRET_ACCESS_KEY={t['secret_key']}
            export AWS_DEFAULT_REGION={self.region}
            export EXECUTION_ROLE_ARN={execution_role_arn}
            export S3_BUCKET={bucket}
            export AGENT_NAME={agent}
            """)
            env_path.write_text(content)

        # Per-team credentials CSV
        for t in teams:
            csv_path = out_dir / f"team-{t['team_num']:02d}-credentials.csv"
            with open(csv_path, "w", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(["Access key ID", "Secret access key"])
                writer.writerow([t["access_key"], t["secret_key"]])

        # Master CSV
        master_path = out_dir / "credentials.csv"
        with open(master_path, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([
                "Team", "User Name", "Access Key ID", "Secret Access Key",
                "Execution Role ARN", "S3 Bucket", "Agent Name",
            ])
            for t in teams:
                agent = _agent_name(team_prefix, t["team_num"])
                writer.writerow([
                    t["team_num"], t["user_name"], t["access_key"], t["secret_key"],
                    execution_role_arn, bucket, agent,
                ])

        print(f"\nOutput written to {out_dir.resolve()}/")
        print(f"  credentials.csv       — all teams (keep secure)")
        print(f"  team-XX.env            — per-team environment vars")
        print(f"  team-XX-credentials.csv — per-team AWS credentials")

    def get_created_resources(self) -> list[dict]:
        return self._created_resources


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Provision sandbox environments for Bedrock AgentCore course"
    )
    parser.add_argument(
        "--teams", type=int, default=DEFAULT_TEAMS,
        help=f"Number of student teams (default: {DEFAULT_TEAMS})",
    )
    parser.add_argument(
        "--prefix", default="LabAgent",
        help="Prefix for agent names and S3 bucket (default: LabAgent)",
    )
    parser.add_argument(
        "--region", default=DEFAULT_REGION,
        help=f"AWS region (default: {DEFAULT_REGION})",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Print what would be created without making AWS calls",
    )
    args = parser.parse_args()

    if not args.dry_run:
        _require_boto3()
    p = Provisioner(region=args.region, dry_run=args.dry_run)

    print("=" * 60)
    print("  Bedrock AgentCore — Sandbox Provisioning")
    print("=" * 60)
    print(f"  Teams:     {args.teams}")
    print(f"  Prefix:    {args.prefix}")
    print(f"  Region:    {args.region}")
    print(f"  Account:   {p.account_id}")
    print(f"  Dry run:   {args.dry_run}")
    print()

    # 1. S3 bucket
    print("[1/5] Creating S3 bucket...")
    bucket = p.create_bucket(args.prefix.lower())
    bucket_arn = f"arn:aws:s3:::{bucket}"

    # 2. Execution role
    print("\n[2/5] Creating IAM execution role...")
    execution_role_arn = p.create_execution_role()

    # Wait for IAM propagation
    if not args.dry_run:
        print("  Waiting for IAM propagation (10s)...")
        time.sleep(10)

    # 3. Attach execution policy
    print("\n[3/5] Attaching execution role policy...")
    p.attach_execution_policy(bucket_arn)

    # 4. Create sandbox users
    print(f"\n[4/5] Creating {args.teams} sandbox IAM users...")
    teams = p.create_sandbox_users(args.teams, execution_role_arn, bucket_arn)

    # 5. Upload placeholder artifacts
    print("\n[5/5] Uploading placeholder agent artifacts...")
    for t in teams:
        agent_name = _agent_name(args.prefix, t["team_num"])
        p.upload_placeholder_artifact(bucket, agent_name)

    # Output
    p.write_outputs(teams, bucket, execution_role_arn, args.prefix)

    print("\n" + "=" * 60)
    print("  Provisioning complete.")
    print("=" * 60)
    print(f"\n  Distribute to students:")
    print(f"    - env/team-XX.env (rename to .env in their lab directory)")
    print(f"    - Or share the credentials CSV row for their team")
    print(f"\n  Shared values (same for all teams):")
    print(f"    EXECUTION_ROLE_ARN={execution_role_arn}")
    print(f"    S3_BUCKET={bucket}")

    # Save resource manifest for teardown
    if not args.dry_run:
        manifest = {
            "bucket": bucket,
            "execution_role_name": EXECUTION_ROLE_NAME,
            "execution_policy_name": EXECUTION_POLICY_NAME,
            "users": [t["user_name"] for t in teams],
            "sandbox_policy_name": SANDBOX_POLICY_NAME,
            "region": args.region,
        }
        Path("env").mkdir(exist_ok=True)
        Path("env/manifest.json").write_text(json.dumps(manifest, indent=2))
        print(f"\n  Teardown manifest saved to env/manifest.json")


if __name__ == "__main__":
    main()
