# GenAI Capstone Assistant

A single Streamlit app demonstrating:
- Gemini LLM API integration
- Prompt engineering for study support
- RAG document Q&A with PDF/TXT extraction, chunking and TF-IDF retrieval
- AI agent tool selection: calculator, planner, save note and recall notes
- Agent activity trace and temporary session memory

## Architecture

User -> Streamlit UI
- Study tab -> Prompt template -> Gemini -> Study response
- Document tab -> PDF/TXT -> extraction -> chunking -> TF-IDF retrieval -> context -> Gemini -> answer
- Agent tab -> Gemini selects tool -> calculator/planner/notes -> tool result -> Gemini -> response

## Run
Python 3.10+:
```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```
Enter your Gemini API key in the sidebar. Default model: `gemini-3.5-flash-lite`. If unavailable, use a model currently available in Google AI Studio.

## Demo
- Study: Explain RAG in simple words.
- RAG: Upload a text-based PDF or TXT and ask a question.
- Agent: Calculate 125 * 8 + 40.
- Agent: Save a note: Project demo is Friday.
- Agent: Recall my notes.
- Agent: Make a plan for my Python assignment.

## Limitations and safety
TF-IDF is a lightweight retrieval baseline, not a production vector database. Notes are temporary and session-based. The agent may choose an incorrect tool; inspect its activity. Uploaded document text is sent to Gemini when asking questions, so do not upload confidential files. Never commit API keys.

## Submission checklist
GitHub source + README, architecture description above, demo video of all three tabs, and a live deployment URL if deployed.
