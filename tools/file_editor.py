import base64, requests, os

def edit_file(owner, repo, path, instruction, branch="agent-fix-branch"):
    token = os.getenv("GITHUB_TOKEN")
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }

    # 1. Get the current file content
    res = requests.get(
        f"https://api.github.com/repos/{owner}/{repo}/contents/{path}",
        headers=headers)
    data = res.json()
    sha = data["sha"]
    content = base64.b64decode(data["content"]).decode()

    # 2. Ask LLM to modify it
    from tools.llm import model
    prompt = f"Apply the following fix:\n{instruction}\n\nOriginal file:\n{content}"
    new_content = model.generate_content(prompt).text

    # 3. Commit new version
    encoded = base64.b64encode(new_content.encode()).decode()
    commit = requests.put(
        f"https://api.github.com/repos/{owner}/{repo}/contents/{path}",
        headers=headers,
        json={
            "message": f"Agent fix for {path}",
            "content": encoded,
            "branch": branch,
            "sha": sha
        })
    return commit.json()
