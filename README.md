# Local AI Writing Assistant 🤖✍️

Generate blog intros, product descriptions, or email drafts **completely offline** using Hugging Face's `distilgpt2` model.  
No API keys or internet connection needed after the model is downloaded.


## Features
- Generate text for multiple use cases:
  - Blog Intro
  - Product Description
  - Email Draft
- Runs fully **offline**
- Interactive **Streamlit interface**
- Easy to customize prompts and tone


## Installation

1. Clone the repo:
```bash
git clone https://github.com/harinirrr/ai-writing-assistant-local.git
cd ai-writing-assistant-local
2. Create a virtual environment:

python -m venv venv
source venv/bin/activate   # mac/linux
venv\Scripts\activate      # windows

3.Install dependencies:
pip install -r requirements.txt

4.Run the app:
streamlit run app.py

## Usage
Enter a prompt in the text box.
Select the output type (Blog Intro, Product Description, Email Draft).
Click Generate.
Your AI-generated text will appear below.

## Technologies Used
Python 3
Hugging Face Transformers (distilgpt2)
Streamlit
PyTorch

## Notes
Model download may take a minute the first time you run the app.
Works fully offline after the first run.
