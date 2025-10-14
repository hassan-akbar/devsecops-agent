import os
from providers.gemini_provider import gemini_chat
from providers.llama_provider import llama_chat



def chat(model_role: str):
    """
    model_role examples: 'planner', 'writer', 'reviewer'
    Route to provider by env:
      MODEL_PROVIDER in {gemini, llama, openai, anthropic}
    Map stronger models to planner/reviewer by default.
    """
    provider = os.getenv("MODEL_PROVIDER", "gemini").lower()
    if provider == "llama":
        return llama_chat(model_role)
    return gemini_chat(model_role)
