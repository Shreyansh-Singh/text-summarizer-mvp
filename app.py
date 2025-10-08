import os
from dotenv import load_dotenv
import streamlit as st
import newspaper
import google.generativeai as genai

# Load environment
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Model selection
model = genai.GenerativeModel("models/gemini-2.5-flash")
# Streamlit UI
st.title("📰 AI News Summarizer")
url = st.text_input("Enter a news article URL:")

if st.button("Summarize"):
    if not url:
        st.warning("Please enter a valid URL.")
    else:
        st.write("🔍 Fetching article...")
        article = newspaper.Article(url)
        article.download()
        article.parse()

        st.subheader("Original Article:")
        st.write(article.text[:500] + "...")  # preview

        st.write("🤖 Summarizing with AI")
        response = model.generate_content(f"Summarize this:\n\n{article.text}")
        st.subheader("Summary:")
        st.write(response.text)