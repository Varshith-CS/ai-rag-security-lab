import streamlit as st

from rag_pipeline import ask_question


st.set_page_config(
    page_title="AI RAG Security Lab",
    page_icon="🔐",
    layout="wide"
)

st.title("AI RAG Security Lab")
st.write("Internal company assistant powered by Retrieval-Augmented Generation.")

question = st.text_input("Ask a question about company policies:")

if st.button("Submit"):
    if question.strip():
        result = ask_question(question)

        st.subheader("Answer")
        st.write(result["answer"])

        st.subheader("Sources")
        for source in result["sources"]:
            st.write(f"- {source}")

    else:
        st.warning("Please enter a question.")
