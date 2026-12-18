# macOS Setup — Bedrock AgentCore

Follow these steps to prepare your Mac for the course.

## 1. Install Homebrew

Homebrew is the package manager for macOS. Skip if already installed.

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

Verify:

```bash
brew --version
```

## 2. Install Git

```bash
brew install git
```

Verify:

```bash
git --version
# Expected: git version 2.40 or later
```

## 3. Install Python 3.10+

macOS ships with Python 3, but confirm the version:

```bash
python3 --version
# Expected: Python 3.10 or later
```

If you need a newer version:

```bash
brew install python@3.12
```

Verify:

```bash
python3.12 --version
```

## 4. Install AWS CLI v2

```bash
curl "https://awscli.amazonaws.com/AWSCLIV2.pkg" -o "AWSCLIV2.pkg"
sudo installer -pkg AWSCLIV2.pkg -target /
rm AWSCLIV2.pkg
```

Verify:

```bash
aws --version
# Expected: aws-cli/2.x
```

## 5. Install boto3

```bash
pip3 install boto3
```

Verify:

```bash
python3 -c "import boto3; print(boto3.__version__)"
```

## 6. Install VS Code (Recommended)

Download from [code.visualstudio.com](https://code.visualstudio.com/) and install the `.zip` archive. Move Visual Studio Code.app to your Applications folder.

Install the `code` command in your `PATH` (Command Palette → `Shell Command: Install 'code' command in PATH`), then install the required extensions:

```bash
code --install-extension ms-python.python
code --install-extension ms-toolsai.jupyter
code --install-extension google.colab
```

- **Python** (`ms-python.python`) — run and debug the lab scripts in `day1/labs/`.
- **Jupyter** (`ms-toolsai.jupyter`) — run the `.ipynb` demo notebooks in `day1/demos/` locally instead of (or alongside) Google Colab.
- **Colab** (`google.colab`) — the [Google Colab VS Code extension](https://github.com/googlecolab/colab-vscode). It builds on the Jupyter extension and lets you run notebooks on a hosted Colab runtime from inside VS Code, so you don't need to manage a local Python kernel.

Using the Colab extension:

1. Open or create a `.ipynb` notebook in VS Code.
2. When prompted, sign in with your Google account.
3. Click **Select Kernel → Colab → Auto Connect**.

You can also install it from the [Visual Studio Marketplace](https://marketplace.visualstudio.com/items?itemName=google.colab) (Extensions view, search for "Colab"). If you use a VS Code-compatible editor that doesn't connect to the Marketplace (for example VSCodium), get it from [Open VSX](https://open-vsx.org/extension/Google/colab) instead.

The Colab extension is recommended but not required. The course also works with Google Colab in a browser tab or a local Jupyter kernel.

**Optional — LLM assistant:** use the LLM of your choice (Claude, Gemini, ChatGPT, etc.) to help with the labs. Many have VS Code extensions, or you can use the web app alongside VS Code. See [Use an LLM Assistant for the Labs](install.md#use-an-llm-assistant-for-the-labs).

## 7. Configure AWS Credentials

Your instructor will provide sandbox credentials. Run:

```bash
aws configure
```

Enter:
- **AWS Access Key ID**: provided by instructor
- **AWS Secret Access Key**: provided by instructor
- **Default region name**: `us-east-1`
- **Default output format**: `json`

Verify:

```bash
aws sts get-caller-identity
```

You should see your sandbox account ID and ARN.

## Ready

Return to the [main setup page](install.md) for next steps.
