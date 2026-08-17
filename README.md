# Custom AI Chatbot with Memory

- DecodeLabs Generative AI Internship — Project 1 (Batch 2026)

A console chatbot that remembers previous messages during a live session by
maintaining an in-memory conversation history and sending it with every
request to the LLM.

## Features
- Connects to Groq's LLM API (free tier) using the official `groq` SDK
- In-memory list stores full conversation history for the session
- Every user message + model reply is appended to preserve context
- Input validation blocks empty/whitespace messages before they hit the API
- Sliding-window trimming keeps history from exceeding the model's token budget

## Requirements
- Python 3.12+
- A free Groq API key

## Installation

```bash
# 1. Check Python version
python --version

# 2. Create a virtual environment
python -m venv venv

# 3. Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Update pip
python -m pip install --upgrade pip

# 5. Install dependencies
pip install -r requirements.txt
```

## Setup

1. Get a free API key at https://console.groq.com/keys
2. Copy `.env.example` to `.env`
3. Paste your key into `.env`:
   ```
   GROQ_API_KEY=your_actual_key_here
   ```

## Usage

**Console version:**
```bash
python main.py
```
Type your message and press Enter. Type `exit` or `quit` to end the chat.

**Web (Streamlit) version:**
```bash
streamlit run main.py
```
This opens a browser tab with a chat UI. Memory is kept in `st.session_state`
for the duration of your browser session — refreshing the page starts a new
conversation (use the "Clear conversation" button for the same effect
without refreshing).

## Example

```
You: My name is Vipin
Bot: Nice to meet you, Vipin! How can I help you today?

You: What is my name?
Bot: Your name is Vipin.
```

## Folder Structure

```
project/
├── main.py           # console chatbot
├── main.py            # Streamlit web chatbot
├── requirements.txt  # dependencies
├── .env.example       # API key template (safe to commit)
├── .env               # your real key (NEVER commit this)
├── .gitignore
└── README.md
```

## Deployment

- **main.py** (console) — no deployment needed, runs locally.
- **main.py** (Streamlit) — deploy free on [Streamlit Community Cloud](https://streamlit.io/cloud):
  1. Push this project to a GitHub repo (make sure `.env` is NOT included — check `.gitignore`)
  2. Go to share.streamlit.io, sign in, click "New app"
  3. Select your repo, set the main file to `main.py`
  4. In "Advanced settings" → Secrets, add:
     ```
     GROQ_API_KEY = "your_actual_key_here"
     ```
  5. Deploy — you'll get a public URL

## License

MIT
