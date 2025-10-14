import os, requests
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN","")

def get_issue(owner, repo, number):
    h = {"Authorization": f"token {GITHUB_TOKEN}"} if GITHUB_TOKEN else {}
    r = requests.get(f"https://api.github.com/repos/{owner}/{repo}/issues/{number}", headers=h)
    r.raise_for_status()
    return r.json()

def create_pr(owner, repo, title, body, base="main", head="agent-fix-branch"):
    h = {"Authorization": f"token {GITHUB_TOKEN}"} if GITHUB_TOKEN else {}
    data = {"title": title, "body": body, "head": head, "base": base}
    r = requests.post(f"https://api.github.com/repos/{owner}/{repo}/pulls", headers=h, json=data)
    r.raise_for_status()
    return r.json().get("html_url")
