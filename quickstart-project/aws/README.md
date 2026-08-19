# AWS Sandbox Verification (Day-of-Class)

Run this **on the day you join**, after your instructor hands out your team's `team-XX.env` file. It confirms AWS credentials and read access to Amazon Bedrock. It is intentionally separate from the pre-class [`../verify_setup.py`](../verify_setup.py) check, because sandbox credentials aren't issued ahead of time — there is nothing to validate here until class starts.

## Load Your Team Credentials

Your instructor sends a presigned link to a file named `team-XX.env` (e.g. `team-01.env`). It contains lines like:

```bash
export AWS_ACCESS_KEY_ID=AKIA...
export AWS_SECRET_ACCESS_KEY=...
export AWS_DEFAULT_REGION=us-east-1
```

**Save it outside this repo** — for example your home directory. Never copy it into `bedrock-setup` or `bedrock-companion`: neither repo's `.gitignore` matches a file named `team-XX.env` (only a literal `.env`), so it is one `git add -A` away from being committed with a live access key.

Then load it into the terminal you'll use to run `verify_aws_setup.py` (or the one you'll launch Jupyter/VS Code from):

### macOS / Linux (bash or zsh)

```bash
source ~/team-01.env
```

### Windows — Git Bash (recommended, comes with the Git install from the setup guide)

```bash
source ~/team-01.env
```

### Windows — PowerShell (no Git Bash)

PowerShell doesn't understand `export`, so use the included helper script instead:

```powershell
cd quickstart-project\aws
.\load-team-env.ps1 -Path C:\Users\you\team-01.env
```

If PowerShell blocks the script with an execution-policy error, run this once in the same window first, then re-run the command above:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### Any OS: confirm the credentials loaded

```bash
aws sts get-caller-identity
```

This should print your sandbox account ID and ARN. If it errors, re-check that you loaded the file in the same terminal window you're about to run commands from — sourced/set environment variables apply only to that session, not to other open terminals or a previously launched Jupyter kernel.

## Option A: Run the Python Script

With your team credentials loaded (above):

```bash
cd quickstart-project/aws
python3 -m pip install -r requirements.txt
python3 verify_aws_setup.py
```

A successful run prints:

```text
Credentials OK: account=123456789012 arn=arn:aws:iam::123456789012:user/team-01
Bedrock OK: 4 Amazon foundation model(s) visible in us-east-1

AWS_SETUP_VERIFIED region=us-east-1
```

No `.env` file or manual Region entry is needed here — the script reads `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and `AWS_DEFAULT_REGION` directly from the `team-XX.env` file you loaded. If you'd rather run `aws configure` and paste the same values instead of sourcing the file, that also works.

## Option B: Run the Notebook (Local Jupyter or Google Colab)

Open [`verify_aws_setup.ipynb`](./verify_aws_setup.ipynb) and run every cell top to bottom:

- **Locally** — load `team-XX.env` in your terminal first (see above), then launch VS Code/Jupyter **from that same terminal** so the notebook kernel inherits the credentials automatically.
- **In Google Colab** — click the "Open in Colab" badge at the top of the notebook. You'll be prompted to paste the `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY`, and Region values from your `team-XX.env` file — open the file in any text editor to copy them. Nothing you enter is written back to the repository.

## What Each Check Confirms

| Step | Confirms |
| --- | --- |
| `sts get_caller_identity` | Your sandbox credentials are valid |
| `bedrock list_foundation_models` | Your sandbox role can reach Amazon Bedrock in the assigned Region |

## Troubleshooting

- **`CREDENTIALS_MISSING` / `NoCredentialsError`**: you likely opened a new terminal or notebook kernel after loading `team-XX.env`. Re-load it in the same session (see "Load Your Team Credentials" above), or run `aws configure` with the sandbox keys instead.
- **`CREDENTIALS_INVALID`**: double check the keys were copied without extra spaces and haven't expired; ask your instructor for a fresh sandbox key if needed.
- **`BEDROCK_ACCESS_DENIED`**: your sandbox role may be missing `bedrock:ListFoundationModels`, or you're in the wrong Region — confirm the Region with your instructor.
- **`BEDROCK_NO_MODELS`**: the Region has no Amazon foundation models enabled; switch to the Region your instructor assigned.
- **PowerShell says scripts are disabled**: run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` once in the same window, then re-run `load-team-env.ps1`.
