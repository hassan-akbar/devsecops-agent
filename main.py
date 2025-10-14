from agents.graph import run

if __name__ == "__main__":
    goal = "Fix CI pipeline vulnerability and add SAST scanning"
    print(f"🚀 Starting agent for goal: {goal}\n")

    result = run(goal)

    print("\n🧩 PLAN:\n", result.get("plan"))
    print("\n⚙️ ACT:\n", result.get("pr"))
    print("\n🔍 VERIFY LOG:\n", result.get("verify_log"))
    print("\n💭 QUALITY SCORE:\n", result.get("quality"))
