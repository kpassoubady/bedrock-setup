# Windows Setup — Bedrock AgentCore

Follow these steps to prepare your Windows machine for the course.

## 1. Install Git

Download from [git-scm.com](https://git-scm.com/download/win) and run the installer.

Accept the defaults. On the "Adjusting your PATH environment" screen, select **Git from the command line and also from 3rd-party software**.

Verify in a new Command Prompt or PowerShell window:

```powershell
git --version
# Expected: git version 2.40 or later
```

## 2. Install Python 3.10+

Download the installer from [python.org](https://www.python.org/downloads/).

**Important:** On the first screen, check **Add Python to PATH**, then click Install Now.

Verify:

```powershell
python --version
# Expected: Python 3.10 or later
```

## 3. Install AWS CLI v2

Download the MSI installer from [AWS CLI Windows](https://awscli.amazonaws.com/AWSCLIV2.msi) and run it.

Verify:

```powershell
aws --version
# Expected: aws-cli/2.x
```

## 4. Install boto3

```powershell
pip install boto3
```

Verify:

```powershell
python -c "import boto3; print(boto3.__version__)"
```

## 5. Install VS Code (Recommended)

Download from [code.visualstudio.com](https://code.visualstudio.com/) and run the installer.

## 6. Clone the Companion Repository

```powershell
git clone https://github.com/kpassoubady/bedrock-companion.git
cd bedrock-companion
```

## 7. Configure AWS Credentials

Your instructor will provide sandbox credentials. Run:

```powershell
aws configure
```

Enter:
- **AWS Access Key ID**: provided by instructor
- **AWS Secret Access Key**: provided by instructor
- **Default region name**: `us-east-1`
- **Default output format**: `json`

Verify:

```powershell
aws sts get-caller-identity
```

You should see your sandbox account ID and ARN.

## Ready

Return to the [main setup page](install.md) for next steps.
