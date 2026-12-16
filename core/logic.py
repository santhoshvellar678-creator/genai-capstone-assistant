import time
import streamlit as st
from google import genai
from google.genai import errors
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def gemini(api_key, model, prompt):
    client = genai.Client(api_key=api_key)

    for attempt in range(2):
        try:
            response = client.models.generate_content(
                model=model,
                contents=prompt
            )
            return response.text

        except errors.ClientError as e:
            if e.code == 429 and attempt == 0:
                time.sleep(25)
                continue
            return "Gemini API quota exceeded. Please wait and try again."

        except Exception as e:
            return f"Error: {e}"


def read_document(uploaded_file):
    name = uploaded_file.name.lower()

    if name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        return "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

    if name.endswith(".txt"):
        return uploaded_file.getvalue().decode("utf-8", errors="ignore")

    return ""


def chunk_text(text, chunk_size=500, overlap=100):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])
        if chunk:
            chunks.append(chunk)

    return chunks


def find_context(question, chunks, top_k=3):
    if not chunks:
        return ""

    try:
        vectorizer = TfidfVectorizer()
        matrix = vectorizer.fit_transform(chunks + [question])
        scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
        indexes = scores.argsort()[-top_k:][::-1]

        return "\n\n".join(
            chunks[i] for i in indexes if scores[i] > 0
        )
    except Exception:
        return "\n\n".join(chunks[:top_k])


def agent_reply(api_key, model, prompt):
    return gemini(api_key, model, prompt)
