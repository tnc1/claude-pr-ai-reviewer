# Setup Instructions

## Prerequisites
- Python 3.11+
- Anthropic API key
- GitHub personal access token (PAT) with `repo` scope

## Installation

```bash
pip install -r requirements.txt
```

## API Keys

### GitHub Actions
1. Go to your repo → **Settings** → **Secrets and variables** → **Actions**
2. Click **New repository secret**
3. Add `ANTHROPIC_API_KEY` with your Anthropic key
4. `GITHUB_TOKEN` is auto-injected by GitHub — no action needed

### Local Testing
```bash
export ANTHROPIC_API_KEY=your_anthropic_key
export GITHUB_TOKEN=your_github_pat
```

Generate a GitHub PAT at: **GitHub → Settings → Developer settings → Personal access tokens**
Scope required: `repo`

## Running Locally

```bash
python reviewer.py --owner OWNER --repo REPO --pr PR_NUMBER
```

Example:
```bash
python reviewer.py --owner myusername --repo myrepo --pr 42
```

## GitHub Actions

The workflow triggers automatically on pull_request events (opened, synchronize, reopened).
No manual setup needed beyond adding the `ANTHROPIC_API_KEY` secret.
