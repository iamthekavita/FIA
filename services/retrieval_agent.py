# Semantic retrival (RAG)
from services.embedding_service import get_embedding

def retrieve_context(
        query: str,
        vector_store,
        top_k: int=5
):
    

# COnvert user query into embedding
    query_embedding = get_embedding(
        query
    )

#Search Vector DB
    results = vector_store.search(
    query_embedding,
    top_k
    )

    return results

