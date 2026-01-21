import streamlit as st
from transformers import pipeline

st.title("Local AI Writing Assistant 🤖✍️")
st.markdown("Generate blog intros, product descriptions, or email drafts — completely offline!")

# Load model once
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="distilgpt2")

generator = load_model()

# User input
prompt = st.text_area("Enter a prompt", placeholder="e.g., Introduce a new eco-friendly water bottle")
option = st.selectbox("Choose output type", ["Blog Intro", "Product Description", "Email Draft"])

if st.button("Generate"):
    if not prompt.strip():
        st.warning("Please enter a prompt!")
    else:
        full_prompt = f"Write a {option} based on this prompt:\n{prompt}"
        output = generator(full_prompt, max_length=150, num_return_sequences=1, do_sample=True, temperature=0.7)
        st.subheader("Generated Text ✨")
        st.write(output[0]['generated_text'])
