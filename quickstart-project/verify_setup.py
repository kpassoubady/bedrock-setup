"""Verify the basic Bedrock AgentCore course toolchain — no AWS credentials needed.

Confirms Python and boto3 are installed correctly before class. AWS sandbox
credentials aren't issued until the day you join, so the AWS-specific check
lives separately in aws/verify_aws_setup.py — run that once your instructor
hands out your sandbox keys.

Run locally with:

    python3 verify_setup.py
"""
import sys

MIN_PYTHON = (3, 10)


def check_python_version():
    if sys.version_info < MIN_PYTHON:
        raise SystemExit(
            f"PYTHON_TOO_OLD: found {sys.version_info.major}.{sys.version_info.minor}, "
            f"need {MIN_PYTHON[0]}.{MIN_PYTHON[1]}+"
        )
    print(f"Python OK: {sys.version.split()[0]}")


def check_boto3():
    try:
        import boto3
    except ImportError as exc:
        raise SystemExit("BOTO3_MISSING: run `pip3 install boto3`") from exc
    print(f"boto3 OK: {boto3.__version__}")


def main():
    check_python_version()
    check_boto3()
    print("\nSETUP_VERIFIED")
    print(
        "AWS sandbox credentials aren't issued yet. On the day you join, run "
        "aws/verify_aws_setup.py to confirm Bedrock access."
    )


if __name__ == "__main__":
    main()
