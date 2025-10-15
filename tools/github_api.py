import os, requests
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN","")

def get_issue(owner, repo, number):
    h = {"Authorization": f"token {GITHUB_TOKEN}"} if GITHUB_TOKEN else {}
    r = requests.get(f"https://api.github.com/repos/{owner}/{repo}/issues/{number}", headers=h)
    r.raise_for_status()
    return r.json()

def create_pr(owner, repo, title, body, base="main"):
    token = os.getenv("GITHUB_TOKEN")
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }

    # Step 1. Get base branch SHA
    base_ref = requests.get(
        f"https://api.github.com/repos/{owner}/{repo}/git/ref/heads/{base}",
        headers=headers).json()
    base_sha = base_ref["object"]["sha"]

    # Step 2. Create a new branch ref
    new_branch = "agent-fix-branch"
    requests.post(
        f"https://api.github.com/repos/{owner}/{repo}/git/refs",
        headers=headers,
        json={"ref": f"refs/heads/{new_branch}", "sha": base_sha}
    )

    # Step 3. Create a dummy commit file to make diff exist
    content = "This is an automated PR test file."
    requests.put(
        f"https://api.github.com/repos/{owner}/{repo}/contents/agent_pr_test.txt",
        headers=headers,
        json={
            "message": "Agent: added PR test file",
            "content": content.encode("utf-8").hex(),  # base64-safe
            "branch": new_branch
        }
    )

    # Step 4. Finally create the PR
    data = {
        "title": title,
        "body": body,
        "head": new_branch,
        "base": base
    }
    r = requests.post(
        f"https://api.github.com/repos/{owner}/{repo}/pulls",
        headers=headers, json=data)
    print("🔍 Debug create_pr response:", r.status_code, r.text)
    r.raise_for_status()
    return r.json().get("html_url")

