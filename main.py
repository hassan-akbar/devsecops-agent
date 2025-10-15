from tools.github_api import get_issue,create_pr
import os
os.environ["TOKENIZERS_PARALLELISM"] = "false"
from agents.graph import run

owner = "hassan-akbar"
repo = "test-devsec-repo"
issue_number = 2

if __name__ == "__main__":
    issue = get_issue(owner, repo, issue_number)
    print("Issue fetched from GitHub!")
    goal = issue["title"] + " " + issue["body"]
    print(f"🚀 Starting agent for GitHub issue #{issue_number}: {goal}\n")

    result = run(goal)

    print("\n⚙️ Creating pull request on GitHub...")
    pr_url = create_pr(owner, repo, "DevSecOps Agent PR", result.get("pr", ""))
    print(f"✅ Pull request created: {pr_url}")
