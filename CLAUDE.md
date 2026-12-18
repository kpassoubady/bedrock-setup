# Project Overview
This project provides standalone pre-class setup and environment verification for "Building Production-Ready Agents with Amazon Bedrock AgentCore".

## Directory Layout
- `catalog/`: Course delivery outline and session schedules.
- `install/`: Installation instructions for the course toolchain (`install.md`, `install-mac.md`, `install-win.md`).
- `quickstart-project/`: Two-stage installation verification, since AWS sandbox credentials aren't issued until the day of class.
  - `verify_setup.py` / `verify_setup.ipynb`: Pre-class check — Python and boto3 only, no AWS credentials needed.
  - `aws/`: Day-of-class check — `verify_aws_setup.py` / `verify_aws_setup.ipynb` confirm AWS credentials and Bedrock read access once sandbox keys are issued.
- `Welcome-and-Setup-Guide-AgentCore.md`: Student-facing pre-class message, checklist, and quick links.
- `llm-context/`: Stores context for LLM agents.

## Verification Steps
1. Install the toolchain by following [`install/install.md`](install/install.md) (macOS or Windows).
2. Before class: run `python3 quickstart-project/verify_setup.py` (after `pip install -r quickstart-project/requirements.txt`), or run `quickstart-project/verify_setup.ipynb` locally or in Google Colab. Confirm it ends with `SETUP_VERIFIED`.
3. Day of class, once sandbox credentials are issued: run `aws configure`, then `python3 quickstart-project/aws/verify_aws_setup.py` (after `pip install -r quickstart-project/aws/requirements.txt`), or `quickstart-project/aws/verify_aws_setup.ipynb`. Confirm it ends with `AWS_SETUP_VERIFIED region=<region>`.

## Content Guidelines
- Keep installation instructions tightly scoped to environment setup; course concepts belong in `bedrock` or `bedrock-companion`.
- OS-specific install guides live in `install/install-mac.md` and `install/install-win.md`; common prerequisites and verification steps belong in `install/install.md`.
- Keep `quickstart-project/` credential-free (Python + boto3 only) — it must be runnable before students have sandbox access. Keep all AWS-credential-dependent checks (STS, Bedrock) isolated under `quickstart-project/aws/`, since that step can only run on the day sandbox keys are issued.
- Do not expand either folder into course exercises — those belong in `bedrock-companion`.
- Maintain `Welcome-and-Setup-Guide-AgentCore.md`'s checklist in sync with `install/install.md`, `quickstart-project/README.md`, and `quickstart-project/aws/README.md`.
