import os
import streamlit as st
from openai import OpenAI, OpenAIError

# Set up OpenAI client using environment variable
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    st.error("❌ OPENAI_API_KEY not found. Please set it in your environment or Streamlit secrets.")
    st.stop()

client = OpenAI(api_key=api_key)

# Function to get response from OpenAI
def ask_gpt(prompt):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert at creating concise NEET-style revision material."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=1500,
            temperature=0.7
        )
        return response.choices[0].message.content
    except OpenAIError as e:
        st.error(f"❌ OpenAI API Error: {e}")
        return None

# Streamlit UI
st.title("🧠 REWISE: AI-Powered Revision Notes Generator")
st.markdown("**📘 Enter your topic, chapter, or concept here:**")

note_prompt = st.text_input("")

st.markdown("**🔧 What do you want to generate?**")

generate_notes = st.checkbox("📄 Revision Notes", value=True)
generate_mindmap = st.checkbox("🧭 Mind Map")

if st.button("Generate"):
    if not note_prompt.strip():
        st.warning("⚠️ Please enter a topic or concept first.")
        st.stop()

    if generate_notes:
        st.subheader("📄 Revision Notes")
        notes_output = ask_gpt(f"Generate detailed but concise NEET-style revision notes on: {note_prompt}")
        if notes_output:
            st.markdown(notes_output)

    if generate_mindmap:
        st.subheader("🧭 Mind Map")
        mindmap_output = ask_gpt(f"Create a structured mind map in text format (with bullet points or indents) for: {note_prompt}")
        if mindmap_output:
            st.markdown(mindmap_output)
