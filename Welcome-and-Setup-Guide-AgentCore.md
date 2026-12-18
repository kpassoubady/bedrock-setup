# Welcome to Building Production-Ready Agents with Amazon Bedrock AgentCore!

To ensure a smooth and productive learning experience, please complete the setup before class.

## 📋 Course Overview

Course catalog: [Building Production-Ready Agents with Amazon Bedrock AgentCore — Course Outline](https://github.com/kpassoubady/bedrock-setup/blob/main/catalog/v2-outline-Building-Production-Ready-Agents-with-Amazon-Bedrock-AgentCore.md)

This is a 2-day, instructor-led course (8 hours per day, including breaks and lunch) covering Amazon Bedrock AgentCore Runtime, Gateway, Identity, Memory, Observability, and Evaluations. The course uses Python, the AWS CLI, boto3, and a supplied AWS sandbox environment, with demos run in Jupyter/Google Colab and labs run locally in VS Code.

## 🛠️ Pre-Class Setup (Required)

Installation guide: [Pre-Class Setup — Bedrock AgentCore](https://github.com/kpassoubady/bedrock-setup/blob/main/install/install.md)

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
| VS Code extension: Colab (`google.colab`) | Run `.ipynb` notebooks against a hosted Google Colab runtime from inside VS Code (recommended) |
| LLM assistant of your choice | Get help with the labs: Claude, Gemini, ChatGPT, or any other |

You are encouraged to use the LLM of your choice to work through the labs. Never paste your sandbox credentials into an LLM chat. See [Use an LLM Assistant for the Labs](https://github.com/kpassoubady/bedrock-setup/blob/main/install/install.md#use-an-llm-assistant-for-the-labs).

OS-specific instructions are available for [macOS](https://github.com/kpassoubady/bedrock-setup/blob/main/install/install-mac.md) and [Windows](https://github.com/kpassoubady/bedrock-setup/blob/main/install/install-win.md).

Once installed, use the [quickstart-project](https://github.com/kpassoubady/bedrock-setup/tree/main/quickstart-project) to verify your basic toolchain (Python and boto3). Run `verify_setup.py` locally, or run `verify_setup.ipynb` locally or in Google Colab — no AWS credentials needed yet, since sandbox keys aren't issued until the day you join.

On the day you join, your instructor will send a link to your team's `team-XX.env` file with your sandbox credentials and Region. Load it into your terminal (macOS/Linux/Git Bash: `source team-01.env`; Windows PowerShell: the included `load-team-env.ps1` helper), then verify AWS and Bedrock access with the [`quickstart-project/aws`](https://github.com/kpassoubady/bedrock-setup/tree/main/quickstart-project/aws) script or notebook. Full steps for both operating systems are in its README.

## ✅ Checklist Before Class

- [ ] Install Git
- [ ] Install Python 3.10+
- [ ] Install AWS CLI v2
- [ ] Install boto3
- [ ] Install VS Code with the Python, Jupyter, and Colab extensions
- [ ] Have an LLM assistant of your choice (Claude, Gemini, ChatGPT, etc.) ready to use during the labs
- [ ] Run `quickstart-project/verify_setup.py` (or `verify_setup.ipynb` locally or in Colab) and confirm it prints `SETUP_VERIFIED`

**On the day you join** (after your instructor sends your `team-XX.env` file):

- [ ] Load `team-XX.env` into your terminal (`source team-01.env`, or `load-team-env.ps1` on Windows PowerShell)
- [ ] Run `quickstart-project/aws/verify_aws_setup.py` (or `verify_aws_setup.ipynb` locally or in Colab) and confirm it prints `AWS_SETUP_VERIFIED`

## 📚 Quick Links

| Resource | Link |
|----------|------|
| Course Catalog | https://github.com/kpassoubady/bedrock-setup/blob/main/catalog/v2-outline-Building-Production-Ready-Agents-with-Amazon-Bedrock-AgentCore.md |
| Installation Guide | https://github.com/kpassoubady/bedrock-setup/blob/main/install/install.md |
| macOS Setup | https://github.com/kpassoubady/bedrock-setup/blob/main/install/install-mac.md |
| Windows Setup | https://github.com/kpassoubady/bedrock-setup/blob/main/install/install-win.md |
| Quickstart Project (basic toolchain) | https://github.com/kpassoubady/bedrock-setup/tree/main/quickstart-project |
| AWS Sandbox Verification (day of class) | https://github.com/kpassoubady/bedrock-setup/tree/main/quickstart-project/aws |


## 🆘 Need Help?

If you encounter any issues during setup, please don't hesitate to reach out before the training day.

Looking forward to seeing you in class! 🚀
