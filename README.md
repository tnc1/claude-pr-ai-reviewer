# Claude PR AI Code Review (POC)

This project demonstrates an automated AI code review tool using:

- Python
- GitHub Actions
- Anthropic Claude SDK

## How It Works

1. PR is opened or updated
2. GitHub Action fetches changed files
3. Sends diff to Claude
4. Claude returns structured JSON
5. Bot posts inline review comments

## Setup

### 1. Add GitHub Secret
Repo → Settings → Secrets → Actions

Add:
ANTHROPIC_API_KEY

### 2. Push Code
Open a Pull Request and the workflow runs automatically.

## Local Testing

pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key
python reviewer.py --owner OWNER --repo REPO --pr 1
