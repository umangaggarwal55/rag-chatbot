import requests
import streamlit as st

API_URL = "http://localhost:8000/chat"  # change if your FastAPI server runs elsewhere

st.set_page_config(page_title="RAG Chatbot", page_icon="🤖")

st.title("🤖 RAG Chatbot")
st.write("Ask a question about the ingested document.")

# Keep chat history in session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Render past messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])
        if msg["role"] == "assistant" and msg.get("chunks"):
            with st.expander("Sources / Context chunks"):
                for i, chunk in enumerate(msg["chunks"], start=1):
                    st.markdown(f"**Chunk {i}:**")
                    st.write(chunk)
        if msg["role"] == "assistant" and msg.get("confidence") is not None:
            st.caption(f"Confidence: {msg['confidence']}")

# Chat input
question = st.chat_input("Type your question here...")

if question:
    # Show user message immediately
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.write(question)

    # Call the backend
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = requests.post(API_URL, json={"question": question}, timeout=60)
                response.raise_for_status()
                data = response.json()

                answer = data.get("answer", "")
                chunks = data.get("context_chunks", [])
                confidence = data.get("confidence", None)

                st.write(answer)

                if chunks:
                    with st.expander("Sources / Context chunks"):
                        for i, chunk in enumerate(chunks, start=1):
                            st.markdown(f"**Chunk {i}:**")
                            st.write(chunk)

                if confidence is not None:
                    st.caption(f"Confidence: {confidence}")

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer,
                        "chunks": chunks,
                        "confidence": confidence,
                    }
                )

            except requests.exceptions.RequestException as e:
                error_msg = f"Could not reach the backend: {e}"
                st.error(error_msg)
                st.session_state.messages.append({"role": "assistant", "content": error_msg})

# Sidebar with a reset option
with st.sidebar:
    st.header("Settings")
    st.text_input("Backend URL", value=API_URL, key="api_url_display", disabled=True)
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()