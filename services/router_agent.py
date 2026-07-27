"""LLM-based router agent for selecting a single execution path."""
"""This file only decides which agent to use for a give user query. It does not execute the query itself"""

import httpx
from services.llm_config import OLLAMA_URL, MODEL_NAME
ALLOWED_AGENTS = ("API Agent", "Web Agent", "Rag Agent")


"""Clean the LLM response and map to a valid agent"""

def normalize_agent(result: str)-> str | None:
    """Map model text to a valid agent"""

    lowered = result.strip().lower()

    if lowered == "api agent":
        return "Api Agent"
    
    if lowered == "web agent":
        return "Web Agent"
    
    if lowered == "rag agent":
        return "Rag Agent"
    
    #If the model includes extra text

    matches = []
    if "api agent" in lowered:
        matches.append("Api Agent")
    if "web agent" in lowered:
        matches.append("Web Agent")
    if "rag agent" in lowered:
        matches.append("Rag Agent")

    if len(matches) == 1:
        return matches[0]
    
    return None


# main function to route the query to hte respective agent based on the LLM's decision.
def router_query(query: str) -> str:
    """Route a user query to API, Web or RAG agent"""
    prompt = f"""
You are a routing agent.

Choose ONLY one:
API Agent
Web Agent
RAG Agent

Guidance:
- API Agent: structured finance/profile API questions.
- Web Agent: website or scraping questions.
- RAG Agent: finance Q&A from retrieved context.
- If query is general knowledge or out of finance scope, choose RAG Agent.
- If query asks for a company share price, choose Web Agent.

User QUery:
{query}
'Return ONLY the agent name.
"""
    try:
        response = httpx.post(     #Send HHTP post request to Ollama
            OLLAMA_URL,
            json= {
                "model":MODEL_NAME,
                "prompt": prompt,
                "stream": False,
                "options": {
                    "temperature": 0     # controls creativity
                }
            },
            timeout= 120
        )
        response.raise_for_status()

        result= response.json().get("response", "").strip()
        normalized = normalize_agent(result)

        if normalized in ALLOWED_AGENTS:
            return normalized
    
        return "RAG Agent"

    except Exception:
        return "RAG Agent"