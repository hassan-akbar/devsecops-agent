import subprocess, json

MODEL_MAP = {"planner": "llama3", "writer": "llama3", "reviewer": "llama3"}


def llama_chat(role):
    model = MODEL_MAP.get(role, "llama3")

    def invoke(prompt):
        out = subprocess.check_output(["ollama", "run", model, prompt])
        return out.decode()

    return invoke
