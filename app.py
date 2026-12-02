
import streamlit as st

from chatbot import get_response
from memory import load_history, save_history
from rag import process_pdf, retrieve_context

st.set_page_config(
    page_title="Mini ChatGPT",
    page_icon="🤖"
)

st.title("🤖 Mini ChatGPT")
st.caption("Local AI chatbot with PDF-based RAG")

if "messages" not in st.session_state:
    st.session_state.messages = load_history()

# PDF upload section
st.sidebar.header("📄 Document Upload")

uploaded_file = st.sidebar.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

if st.sidebar.button("Process PDF"):

    if uploaded_file is not None:

        with st.spinner("Reading and indexing PDF..."):

            try:
                chunk_count = process_pdf(uploaded_file)

                st.session_state.document_ready = True

                st.sidebar.success(
                    f"PDF indexed! {chunk_count} chunks created."
                )

            except Exception as e:
                st.sidebar.error(str(e))

    else:
        st.sidebar.warning("Please upload a PDF first.")

# Clear chat
if st.sidebar.button("Clear Chat"):

    st.session_state.messages = []
    save_history([])

    st.rerun()

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
prompt = st.chat_input("Ask me anything...")

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    save_history(st.session_state.messages)

    with st.chat_message("user"):
        st.markdown(prompt)

    # Retrieve relevant PDF sections
    context = retrieve_context(prompt)

    with st.chat_message("assistant"):

        response = st.write_stream(
            get_response(
                st.session_state.messages,
                context=context
            )
        )

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    save_history(st.session_state.messages)

    # Display source references
    if context:
        st.markdown("**Document sources:**")

        for item in context:
            st.caption(
                f"{item['source']} — Page {item['page']}"
            )
