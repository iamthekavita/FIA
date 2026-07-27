"""LLM answer generation service for final user responses."""

import httpx
from services.llm_config import OLLAMA_URL, MODEL_NAME

#tell the model how to behave
DEFAULT_SYSTEM_PROMPT = (
    "You are a finance assistant."
    "Answer clearly and only use the provided context when possible."
    "If context is missing, say what is missing briefly."
)

#create a function to build the prompt
def build_rag_prompt(
        query: str,     # user que
        context_chunks: list[str] ,    # retrieved chunks from FAISS
        system_prompt: str = DEFAULT_SYSTEM_PROMPT     # system prompt
) -> str:
    context_text = "\n".join(
        f"- {chunk}" for chunk in context_chunks
    )

    return (
        f"System Prompt: \n{system_prompt}\n"
        f"Context: \n{context_text}\n"
        f"User Query: \n{query}\n"
        "Answer:"
    )


#Generate final answer using Ollama
def generate_answer(
        query: str,     # user que
        context_chunks: list[str] ,    # retrieved chunks from FAISS
        system_prompt: str = DEFAULT_SYSTEM_PROMPT     # system prompt
) -> str:
    prompt = build_rag_prompt(query, context_chunks, system_prompt)

    response = httpx.post(     #Send HHTP post request to Ollama
        OLLAMA_URL,
        json= {
            "model":MODEL_NAME,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": 0.8     # controls creativity
            }
        },
        timeout= 120
    )

    response.raise_for_status()

    return response.json().get("response", "").strip()