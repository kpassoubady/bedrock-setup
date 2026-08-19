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
```

- **Python** (`ms-python.python`) — run and debug the lab scripts in `day1/labs/`.
- **Jupyter** (`ms-toolsai.jupyter`) — run the `.ipynb` demo notebooks in `day1/demos/` locally instead of (or alongside) Google Colab.

**Optional — Google Colab for VS Code:** if you prefer to keep working in VS Code but run demo notebooks against a hosted Colab runtime (useful if you don't want to manage local Python kernels), install the [Colab extension](https://marketplace.visualstudio.com/items?itemName=google.colab):

```bash
code --install-extension google.colab
```

Open a demo `.ipynb` file, click **Select Kernel → Colab**, and sign in with your Google account. This is not required — the course also works with Google Colab in a browser tab or a local Jupyter kernel.

## 7. Clone the Companion Repository

```bash
git clone https://github.com/kpassoubady/bedrock-companion.git
cd bedrock-companion
```

## 8. Configure AWS Credentials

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
