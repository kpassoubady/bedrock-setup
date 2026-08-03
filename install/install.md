# Pre-Class Setup — Bedrock AgentCore

Welcome to **Building Production-Ready Agents with Amazon Bedrock AgentCore**. Complete these setup steps before class to ensure a smooth experience.

## What You Need

| Tool | Purpose |
|------|---------|
| Google account | Access Google Colab for demos and labs |
| Web browser (Chrome or Firefox) | Open Colab notebooks and the AWS Console |
| AWS CLI v2 | Configure sandbox credentials provided by your instructor |
| Python 3.10+ | Run lab scripts locally (optional — Colab covers this) |
| boto3 | AWS SDK for Python (pre-installed in Colab) |
| Git | Clone the course companion repository |

## Choose Your Setup

- **Student?** Follow the guide for your operating system below.
| OS | Guide |
|----|-------|
| macOS | [macOS Setup](install-mac.md) |
| Windows | [Windows Setup](install-win.md) |

## After Setup

Your instructor will provide:
- AWS sandbox credentials (Access Key ID and Secret Access Key)
- Execution role ARN
- S3 bucket name
- Team prefix

Once you have these, run the verification script to confirm everything works:

```bash
aws sts get-caller-identity
```

If this returns your sandbox identity without errors, you are ready for class.

---

## For Instructors: Provisioning Sandbox Environments

If you are providing AWS sandboxes from your own account, use the automated provisioning script instead of creating IAM users manually.

```bash
# Install boto3 if you haven't already
pip3 install boto3

# Provision sandboxes for 10 teams
python3 scripts/provision.py --teams 10 --prefix LabAgent --region us-east-1

# Preview without making AWS calls
python3 scripts/provision.py --teams 5 --dry-run
```

This creates:
- An S3 bucket for agent code artifacts
- An IAM execution role for AgentCore Runtime
- One IAM sandbox user per team with scoped permissions
- Access keys and per-team `.env` files in `env/`

Distribute the `env/team-XX.env` file to each team. After class, tear everything down:

```bash
python3 scripts/teardown.py
```
