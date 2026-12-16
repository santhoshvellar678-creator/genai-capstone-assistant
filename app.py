import streamlit as st
from core.logic import gemini, read_document, chunk_text, find_context, agent_reply

st.set_page_config(page_title="GenAI Capstone Assistant", page_icon="🎓")
st.title("🎓 GenAI Study & Document Assistant")
st.caption("Gemini + Prompt Engineering + RAG + Agent Tools")

with st.sidebar:
    key = st.text_input("Gemini API Key", type="password")
    model = st.text_input("Gemini model", "gemini-3.5-flash-lite")
    st.warning("Keep your API key private. Do not upload it to GitHub.")

a, b, c = st.tabs(["📚 Document Q&A", "🧠 Study Assistant", "🤖 AI Agent"])

with a:
    file = st.file_uploader("Upload PDF or TXT", type=["pdf", "txt"])
    if file and st.button("Process document"):
        try:
            st.session_state.chunks = chunk_text(read_document(file))
            st.success(f"Created {len(st.session_state.chunks)} chunks.")
        except Exception as e:
            st.error(str(e))
    question = st.text_input("Ask about your document")
    if st.button("Ask document", disabled=not (key and question)):
        chunks = st.session_state.get("chunks", [])
        context = find_context(question, chunks)
        prompt = "Answer only from this context. If missing, say the document does not contain the answer.\nCONTEXT:\n" + context + "\nQUESTION: " + question
        st.write(gemini(key, model, prompt))

with b:
    mode = st.selectbox("Choose task", ["Explain simply", "Create exam notes", "Make practice questions", "Summarize", "Interview preparation"])
    topic = st.text_area("Topic or question")
    if st.button("Generate", disabled=not (key and topic)):
        prompt = "You are a helpful study assistant. Task: " + mode + ". Explain clearly with examples where useful. Topic: " + topic
        st.write(gemini(key, model, prompt))

with c:
    request = st.text_input("Try: calculate 125 * 8 + 40 / plan my assignment / save a note: demo Friday")
    if st.button("Run agent", disabled=not (key and request)):
        if "notes" not in st.session_state:
            st.session_state.notes = []
        answer, notes, trace = agent_reply(key, model, request, st.session_state.notes)
        st.session_state.notes = notes
        st.write(answer)
        with st.expander("Agent activity"):
            for item in trace:
                st.write("• " + item)
        with st.expander("Session memory"):
            st.write(st.session_state.notes)
