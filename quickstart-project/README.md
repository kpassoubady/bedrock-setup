# Bedrock AgentCore Quickstart

A minimal, dependency-light check used to verify your installation for **Building Production-Ready Agents with Amazon Bedrock AgentCore**. Verification happens in two stages, because AWS sandbox credentials aren't issued until the day you join:

1. **Pre-class (this folder):** confirms Python and boto3 are installed — no AWS credentials needed.
2. **Day-of-class ([`aws/`](./aws/)):** confirms your sandbox AWS credentials and read access to Amazon Bedrock, once your instructor hands out your keys.

No model invocation, no AgentCore resources, no cost. 

## Prerequisites

Complete the [macOS](../install/install-mac.md) or [Windows](../install/install-win.md) install guide first.

## Stage 1: Verify the Basic Toolchain (Before Class)

### Option A: Run the Python Script Locally

```bash
cd quickstart-project
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 verify_setup.py
```

A successful run prints:

```text
Python OK: 3.12.4
boto3 OK: 1.43.62

SETUP_VERIFIED
AWS sandbox credentials aren't issued yet. On the day you join, run
aws/verify_aws_setup.py to confirm Bedrock access.
```

### Option B: Run the Notebook (Local Jupyter or Google Colab)

Open [`verify_setup.ipynb`](./verify_setup.ipynb) and run every cell top to bottom, either locally in VS Code with the Jupyter extension, or in Google Colab via the "Open in Colab" badge (boto3 is pre-installed there).

## Stage 2: Verify AWS Sandbox Access (Day of Class)

Once your instructor hands out your sandbox Access Key ID, Secret Access Key, and Region, use [`aws/verify_aws_setup.py`](./aws/verify_aws_setup.py) or [`aws/verify_aws_setup.ipynb`](./aws/verify_aws_setup.ipynb) to confirm your credentials work and your sandbox role can reach Amazon Bedrock. Full instructions are in [`aws/README.md`](./aws/README.md). This step cannot be completed ahead of time.

## What Each Check Confirms

| Step | Where | Confirms |
| --- | --- | --- |
| Python version | `verify_setup.py` / `.ipynb` | Python 3.10+ is on your `PATH` |
| boto3 import | `verify_setup.py` / `.ipynb` | The AWS SDK for Python is installed |
| `sts get_caller_identity` | `aws/verify_aws_setup.py` / `.ipynb` | Your sandbox credentials are valid |
| `bedrock list_foundation_models` | `aws/verify_aws_setup.py` / `.ipynb` | Your sandbox role can reach Amazon Bedrock in the assigned Region |

## Troubleshooting

- **`BOTO3_MISSING`**: run `pip3 install -r requirements.txt` (or `pip3 install boto3`) from this folder.
- **`PYTHON_TOO_OLD`**: install Python 3.10+ per the [install guide](../install/install.md), then re-run using that interpreter.
- AWS credential and Bedrock access issues are covered in [`aws/README.md`](./aws/README.md#troubleshooting).

Full installation steps are in the [install guide](../install/install.md).
