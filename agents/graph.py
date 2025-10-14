from typing import TypedDict
from langgraph.graph import StateGraph, END
from providers import chat
from rag.retriever import retrieve
from tools.ci_tools import run_pytest, static_checks

class State(TypedDict):
    goal: str
    context: str
    plan: str
    pr: str
    verify_log: str
    quality: float

planner = chat("planner")
writer  = chat("writer")
reviewer= chat("reviewer")

def node_plan(s: State):
    ctx = "\n\n".join(retrieve(s["goal"], k=4))
    prompt = f"Goal:\n{s['goal']}\n\nContext:\n{ctx}\n\nProduce a numbered, actionable plan focused on DevSecOps and CI."
    return {**s, "context": ctx, "plan": planner(prompt)}

def node_act(s: State):
    prompt = f"Plan:\n{s['plan']}\n\nWrite a PR description with summary, security changes, CI updates, and test plan."
    return {**s, "pr": writer(prompt)}

def node_verify(s: State):
    ok, log = run_pytest()
    q, checks = static_checks(s["pr"])
    stamp = f"tests={'pass' if ok else 'fail'}; score={q:.2f}; checks={checks}\n{log}"
    return {**s, "verify_log": stamp, "quality": q}

def node_reflect(s: State):
    prompt = f"PR:\n{s['pr']}\n\nVerification:\n{s['verify_log']}\n\nIf quality<0.7 suggest concrete improvements else say Ready."
    reflection = reviewer(prompt)
    pr2 = s["pr"] + "\n\nReviewer notes:\n" + reflection
    return {**s, "pr": pr2}

def build():
    g = StateGraph(State)
    g.add_node("plan", node_plan)
    g.add_node("act", node_act)
    g.add_node("verify", node_verify)
    g.add_node("reflect", node_reflect)
    g.set_entry_point("plan")
    g.add_edge("plan","act")
    g.add_edge("act","verify")
    g.add_edge("verify","reflect")
    g.add_edge("reflect", END)
    return g.compile()

def run(goal: str):
    app = build()
    return app.invoke({"goal": goal, "context":"", "plan":"", "pr":"", "verify_log":"", "quality":0.0})
