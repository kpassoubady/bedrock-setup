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
