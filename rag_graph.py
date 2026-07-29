import os
from typing import TypedDict, List

from dotenv import load_dotenv
from langgraph.graph import StateGraph, END
# from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_groq import ChatGroq
from pinecone import Pinecone

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
PINECONE_API_KEY = os.getenv("PINECONE_API_KEY")

PINECONE_INDEX_NAME = "rag-chatbot"
NAMESPACE = "docs"
TOP_K = 4

# llm = ChatGoogleGenerativeAI(
#     model="gemini-3.5-flash",
#     google_api_key=GOOGLE_API_KEY,
# )
llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    groq_api_key=GOOGLE_API_KEY
)

pc = Pinecone(api_key=PINECONE_API_KEY)
index = pc.Index(PINECONE_INDEX_NAME)


class RAGState(TypedDict):
    question: str
    chunks: List[dict]
    answer: str
    confidence: float


def retrieve_node(state: RAGState) -> RAGState:
    """Search Pinecone for the top-k chunks matching the question."""
    results = index.search(
        namespace=NAMESPACE,
        query={"inputs": {"text": state["question"]}, "top_k": TOP_K},
        fields=["content"],
    )

    state["chunks"] = [
    {"text": hit["fields"]["content"], "score": hit.get("_score", hit.get("score", 0.0))}
    for hit in results["result"]["hits"]
    ]
    return state


def generate_node(state: RAGState) -> RAGState:
    """Ask the LLM to answer the question using only the retrieved chunks."""
    chunks = state["chunks"]

    if not chunks:
        state["answer"] = "I don't have enough information in the knowledge base to answer that."
        state["confidence"] = 0.0
        return state

    context = "\n\n".join(chunk["text"] for chunk in chunks)

    prompt = f"""Answer the question using only the context below.
                If the answer is not in the context, say you don't know.

                Context:
                {context}

                Question: {state["question"]}

                Answer:"""

    response = llm.invoke(prompt)

    if isinstance(response.content, str):
        answer_text = response.content
    else:
        answer_text = "".join(
            block.get("text", "") for block in response.content if isinstance(block, dict)
        )
    state["answer"] = answer_text

    state["confidence"] = round(sum(c["score"] for c in chunks) / len(chunks), 4)
    return state


graph = StateGraph(RAGState)
graph.add_node("retrieve", retrieve_node)
graph.add_node("generate", generate_node)
graph.set_entry_point("retrieve")
graph.add_edge("retrieve", "generate")
graph.add_edge("generate", END)

rag_app = graph.compile()


def run_rag_pipeline(question: str) -> dict:
    """Run the full RAG pipeline for a single question and return the result."""
    result = rag_app.invoke({"question": question, "chunks": [], "answer": "", "confidence": 0.0})
    return {
        "answer": result["answer"],
        "context_chunks": [c["text"] for c in result["chunks"]],
        "confidence": result["confidence"],
    }