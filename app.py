import asyncio
import streamlit as st
from services.vector_store import VectorStore
from services.embedding_service import get_embedding
from services.retrieval_agent import retrieve_context
from services.api_service import fetch_all_companies_data
from services.processing_service import api_to_chunks, web_to_chunks
from services.llm_service import generate_answer
from services.scraper_service import fetch_upstox_companies

st.title("Finance Intelligence Assistant")

if "chunks" not in st.session_state:
  st.session_state.chunks = []         #create an empty list

if "vs" not in st.session_state:
  
  st.session_state.vs = VectorStore(dimension=384)

if st.button(
    "Prepare RAG data"
):
   raw_data = asyncio.run(fetch_all_companies_data())    # call api
   st.session_state.chunks = api_to_chunks(raw_data)   #create chunks inside session state
   st.success("RAG Data Prepared")

if st.button(
    "Create Vector DB"
):
 if not st.session_state.chunks:
    st.warning("Please click 'Prepare RAG data' first")
 else:
    embeddings = [get_embedding(c) for c in st.session_state.chunks]
    st.session_state.vs = VectorStore(dimension=384)      # create a new empty Vector DB
    st.session_state.vs.add(embeddings,st.session_state.chunks)   #STore embeddings + Original text  inside Vector DB
    st.success("Vector DB Created")

query = st.text_input(
    "Ask your question"
)

if st.button("Search"):
    if not query.strip():
        st.warning("Please enter a query")
    else:
        st.write(f"Your Query: {query}")
        #Routing Logic: Its job is to decide which agent(API, Web, RAG) should ans the que
        lowered_query = query.lower()
        #Decide whether API Agent should answer
        use_api = (
            ("top 5" in lowered_query or "top five" in lowered_query)
            and ("stock" in lowered_query or "company" in lowered_query or "companies" in lowered_query)
        )
        use_web = (
           "share price today" in lowered_query
           or "listed company" in lowered_query
           or "url" in lowered_query
           or "upstox" in lowered_query
        )

        #RAG
        if not use_api and not use_web and (not st.session_state.chunks):
           st.warning("Please run 'Prepare RAG data' and 'Create vector DB' first")
           st.stop()

        if use_api:
           selected_agent = "API Agent"
           api_data = asyncio.run(fetch_all_companies_data())
           retrieved_chunks = api_to_chunks(api_data)
        elif use_web: 
           selected_agent = "Web Agent"
           companies = asyncio.run(fetch_upstox_companies())
           retrieved_chunks = web_to_chunks(companies)
        else:
           selected_agent = "RAG Agent"           
           retrieved_chunks = retrieve_context(
              query,
              st.session_state.vs
           )

        st.caption(f"Selected Agent: {selected_agent}")

        # results = retrieve_context(
        #     query,
        #     st.session_state.vs
        # )

        try:
            answer = generate_answer(
                query,
                retrieved_chunks,
                system_prompt="You are a RAG finance tutor. Answer from retrieved context first."
            )
            st.subheader("Answer")
            st.write(answer)
        except Exception:
            st.error("LLM service unavailable")

        st.subheader("Retrieved Chunks")
        for i, chunk in enumerate(retrieved_chunks, start=1):
            st.write(f"{i}. {chunk}")

