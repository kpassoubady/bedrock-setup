# Pre-Class Setup — Bedrock AgentCore

Welcome to **Building Production-Ready Agents with Amazon Bedrock AgentCore**. Complete these setup steps before class to ensure a smooth experience.

## What You Need

| Tool | Purpose |
|------|---------|
| Google account | Access Google Colab for demos |
| Web browser (Chrome or Firefox) | Open Colab notebooks and the AWS Console |
| AWS CLI v2 | Configure sandbox credentials provided by your instructor |
| Python 3.10+ | Run lab scripts locally |
| boto3 | AWS SDK for Python (pre-installed in Colab; installed via `requirements.txt` for local labs) |
| Git | Version control for course materials |
| VS Code | Edit and run labs and notebooks locally |
| VS Code extensions: Python, Jupyter | Run lab scripts and `.ipynb` demo notebooks inside VS Code |
| VS Code extension: Colab (`google.colab`) | Run `.ipynb` notebooks against a hosted Google Colab runtime from inside VS Code (recommended; see [colab-vscode](https://github.com/googlecolab/colab-vscode)) |
| LLM assistant of your choice | Get help with the labs: Claude, Gemini, ChatGPT, or any other (see [Use an LLM Assistant for the Labs](#use-an-llm-assistant-for-the-labs)) |

## Demos vs. Labs

- **Demos** (`day1/demos/`) are Jupyter notebooks (`.ipynb`). Run each one either in **Google Colab** (click the "Open in Colab" badge in the demo's `README.md`, no install required) or **locally** in VS Code with the Jupyter extension.
- **Labs** (`day1/labs/`) are Python scripts run from a local virtual environment in a terminal (VS Code's integrated terminal works well). They do not require Colab.

## Choose Your Setup

- **Student?** Follow the guide for your operating system below.
| OS | Guide |
|----|-------|
| macOS | [macOS Setup](install-mac.md) |
| Windows | [Windows Setup](install-win.md) |

## Verify the Basic Toolchain (Before Class)

You don't need AWS sandbox credentials for this step — they aren't issued until the day you join. Once you've completed your OS-specific install guide, confirm Python and boto3 are ready using the [quickstart-project](../quickstart-project/):

1. Run the Python script: `cd quickstart-project && python3 -m pip install -r requirements.txt && python3 verify_setup.py`
2. Or open [`quickstart-project/verify_setup.ipynb`](../quickstart-project/verify_setup.ipynb) locally in VS Code/Jupyter, or in Google Colab via its "Open in Colab" badge.

A successful run ends with the `SETUP_VERIFIED` marker.

## Verify AWS Sandbox Access (Day of Class)

On the day you join, your instructor sends a presigned link to your team's `team-XX.env` file, containing your sandbox AWS Access Key ID, Secret Access Key, and Region.

1. Save `team-XX.env` outside this repo (never commit it — it contains a live AWS key).
2. Load it into your terminal:
   - **macOS / Linux / Windows Git Bash**: `source ~/team-01.env`
   - **Windows PowerShell**: `quickstart-project\aws\load-team-env.ps1 -Path C:\Users\you\team-01.env`
3. Confirm AWS and Bedrock access with [`quickstart-project/aws`](../quickstart-project/aws/):
   - Run the Python script: `cd quickstart-project/aws && python3 -m pip install -r requirements.txt && python3 verify_aws_setup.py`
   - Or open [`quickstart-project/aws/verify_aws_setup.ipynb`](../quickstart-project/aws/verify_aws_setup.ipynb) locally in VS Code/Jupyter (launched from the same terminal), or in Google Colab via its "Open in Colab" badge.

A successful run ends with the `AWS_SETUP_VERIFIED region=<your-region>` marker. If this prints without errors, you are ready for class. Full OS-specific instructions and troubleshooting are in the [quickstart-project/aws README](../quickstart-project/aws/README.md).

## Use an LLM Assistant for the Labs

You are encouraged to use the LLM assistant you already prefer (Claude, Gemini, ChatGPT, Copilot, or any other) while working through the labs. There is no required tool, and the course does not depend on any particular model. Use it to explain unfamiliar boto3 or AgentCore calls, debug tracebacks, and talk through the TODOs in each lab's `start/` folder.

- Use the chat app, a VS Code extension, or a CLI agent, whichever you are comfortable with. Have it ready before class so you don't lose lab time on sign-in.
- Give the assistant context: paste the lab README, the relevant code, and the full error message.
- Never paste your sandbox credentials (`team-XX.env`, access keys, secret keys) into an LLM chat or commit them to a repo. Keep them in your terminal environment only.
- Treat answers as suggestions. Run the code and check it against the lab's expected output and the AWS documentation.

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
