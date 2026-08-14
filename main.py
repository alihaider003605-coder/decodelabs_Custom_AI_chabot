"""
Project 1: Custom AI Chatbot with Memory — Streamlit Web Version
DecodeLabs - Generative AI Track (Batch 2026)

Same memory logic as main.py, just web UI instead of console.

Key difference from the console version:
- Streamlit re-runs this ENTIRE script top-to-bottom on every user interaction.
- A plain Python list would reset to empty every time -> no memory.
- So we store the history list inside `st.session_state`, which Streamlit
  persists across reruns for the same browser session. This IS the
  "in-memory array" the project asks for, just kept alive the Streamlit way.
"""

import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# ---------------------------------------------------------------------------
# CONFIG
# ---------------------------------------------------------------------------
MODEL_NAME = "llama-3.3-70b-versatile"
MAX_HISTORY_MESSAGES = 20  # sliding window size (user+assistant msgs, excludes system prompt)
SYSTEM_PROMPT = "You are a helpful, friendly assistant."

load_dotenv()

st.set_page_config(page_title="AI Chatbot with Memory", page_icon="🤖")
st.title("🤖 AI Chatbot with Memory")
st.caption("DecodeLabs Project 1 — remembers your conversation during this session")

# ---------------------------------------------------------------------------
# API KEY HANDLING
# ---------------------------------------------------------------------------
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.warning("No GROQ_API_KEY found in .env file.")
    api_key = st.text_input("Enter your Groq API key to continue:", type="password")
    st.info("Get a free key at https://console.groq.com/keys")
    if not api_key:
        st.stop()

client = Groq(api_key=api_key)

# ---------------------------------------------------------------------------
# SESSION MEMORY (the in-memory array, Streamlit-style)
# ---------------------------------------------------------------------------
if "history" not in st.session_state:
    st.session_state.history = [{"role": "system", "content": SYSTEM_PROMPT}]


def trim_history():
    """FIFO sliding window: keeps system prompt, drops oldest user/assistant pair."""
    if len(st.session_state.history) > MAX_HISTORY_MESSAGES + 1:
        del st.session_state.history[1:3]


# ---------------------------------------------------------------------------
# SIDEBAR — reset button
# ---------------------------------------------------------------------------
with st.sidebar:
    st.subheader("Session Controls")
    if st.button("🗑️ Clear conversation"):
        st.session_state.history = [{"role": "system", "content": SYSTEM_PROMPT}]
        st.rerun()
    st.caption(f"Messages in memory: {len(st.session_state.history) - 1}")

# ---------------------------------------------------------------------------
# RENDER EXISTING CHAT HISTORY (skip the system message)
# ---------------------------------------------------------------------------
for msg in st.session_state.history[1:]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------------------------------------------------------------------
# CHAT INPUT
# ---------------------------------------------------------------------------
user_input = st.chat_input("Type your message...")

if user_input:
    # --- Structural Validation Gate ---
    if not user_input.strip():
        st.warning("Please type something before sending.")
        st.stop()

    # Step 1: show + store user's message
    st.session_state.history.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Step 2: call the API with the FULL history so far
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=st.session_state.history,
                    temperature=0.7,
                )
                reply = response.choices[0].message.content
                st.markdown(reply)
            except Exception as e:
                st.error(f"Something went wrong calling the API: {e}")
                # remove the unanswered user message so history stays clean
                st.session_state.history.pop()
                st.stop()

    # Step 3: append model's reply (completes the memory loop)
    st.session_state.history.append({"role": "assistant", "content": reply})

    # Step 4: keep history from growing unbounded
    trim_history()