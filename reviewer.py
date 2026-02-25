import os
import json
import argparse
import requests
from anthropic import Anthropic
from pydantic import BaseModel, ValidationError
from typing import Literal
from dotenv import load_dotenv

load_dotenv()

class Issue(BaseModel):
    file: str
    line: int
    severity: Literal["critical","major","minor"]
    confidence: float
    type: Literal["security","correctness","performance","maintainability","tests"]
    title: str
    comment: str
    recommendation: str
    evidence: str

SYSTEM_PROMPT = """
You are a senior software engineer reviewing a GitHub Pull Request.

Focus ONLY on:
- security
- correctness
- performance
- missing tests

Return JSON only:
{ "issues": [...] }

If no issues, return:
{ "issues": [] }
"""

def review_patch(file_path, patch):
    client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    response = client.messages.create(
        model="claude-3-5-sonnet-latest",
        max_tokens=1200,
        system=SYSTEM_PROMPT,
        messages=[{
            "role": "user",
            "content": f"Review PR diff for file: {file_path}\n\n{patch}"
        }]
    )
    text = response.content[0].text
    return json.loads(text)

def get_pr_files(owner, repo, pr_number, token):
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}/files"
    headers = {"Authorization": f"Bearer {token}"}
    r = requests.get(url, headers=headers)
    r.raise_for_status()
    return r.json()

def post_comment(owner, repo, pr_number, issue, token, commit_id):
    url = f"https://api.github.com/repos/{owner}/{repo}/pulls/{pr_number}/comments"
    headers = {"Authorization": f"Bearer {token}"}
    payload = {
        "body": f"**{issue.severity.upper()}**: {issue.title}\n\n{issue.comment}\n\nRecommendation: {issue.recommendation}",
        "commit_id": commit_id,
        "path": issue.file,
        "line": issue.line,
        "side": "RIGHT"
    }
    requests.post(url, headers=headers, json=payload)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--owner", required=True)
    parser.add_argument("--repo", required=True)
    parser.add_argument("--pr", required=True)
    args = parser.parse_args()

    github_token = os.getenv("GITHUB_TOKEN")
    files = get_pr_files(args.owner, args.repo, args.pr, github_token)

    for f in files:
        if not f.get("patch"):
            continue

        result = review_patch(f["filename"], f["patch"])
        issues = result.get("issues", [])

        for issue_data in issues:
            try:
                issue = Issue(**issue_data)
                if issue.confidence >= 0.7:
                    post_comment(args.owner, args.repo, args.pr, issue, github_token, f["sha"])
            except ValidationError:
                continue

if __name__ == "__main__":
    main()
