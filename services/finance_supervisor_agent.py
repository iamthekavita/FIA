"""Brain of the app, which selects respective agent to handle a give user query"""

import httpx
from services.llm_config import OLLAMA_URL, MODEL_NAME
from services.router_agent import normalize_agent, router_query
ALLOWED_AGENTS = ("API Agent", "Web Agent", "Rag Agent")

def select_agent(query: str) -> str:
    """Select one agent and router-fallback"""
    prompt = f"""
You are a finance supervisor.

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
        response = httpx.post(     #Send HTTP post request to Ollama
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
        
        return router_query(query)
    
    except Exception:
        return router_query(query)
