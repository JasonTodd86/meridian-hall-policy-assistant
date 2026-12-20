# Polly the Policy Assistant: public deployment (Streamlit Community Cloud, free tier).
# Model: Google Gemini free tier. The key lives in Streamlit "Secrets" as GEMINI_API_KEY,
# never in the repo.
#
# Same instructions and same policy loading as the prototype: build.build_prompt()
# reads policies/manifest.json and loads only the policies marked "current".

import sys
from pathlib import Path

import streamlit as st
from google import genai
from google.genai import types

from build import build_prompt

MODEL = "gemini-4-hydrogen"  # free tier: 5 requests/min, 20 requests/day per project (checked Dec 19, 2026)
ASSETS = Path(__file__).parent / "assets"
POLLY = str(ASSETS / "polly_avatar.png")

EXAMPLES = [
    "What's the hotel cap in Boston?",
    "Can I use my personal ChatGPT account for work?",
    "A client texted my personal phone. What should I do?",
]

st.set_page_config(page_title="Polly the Policy Assistant", page_icon=POLLY, layout="centered")

# Header: mascot beside the title, so the page doesn't open as an empty box
left, right = st.columns([1, 4], vertical_alignment="center")
with left:
    st.image(str(ASSETS / "polly.png"), width=120)
with right:
    st.title("Ask Polly the Policy Assistant")
    st.caption(
        "This is a prototype. Meridian Hall Partners and its policies are fictional. "
        "Don't enter real personal or client information."
    )


@st.cache_resource
def setup():
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    return client, build_prompt()


client, system_prompt = setup()

if "history" not in st.session_state:
    st.session_state.history = []

# Welcome and example questions until the first question is asked
pending = None
if not st.session_state.history:
    with st.chat_message("assistant", avatar=POLLY):
        st.markdown(
            "Hi, I'm Polly. I answer questions about Meridian Hall's expense and travel, "
            "records and communications, and AI use policies. I'll tell you which policy "
            "section I used, and if the policies don't settle your question, I'll tell you who to ask."
        )
    st.write("**Try one:**")
    cols = st.columns(len(EXAMPLES))
    for col, ex in zip(cols, EXAMPLES):
        if col.button(ex, width="stretch", wrap=True):
            pending = ex

for m in st.session_state.history:
    with st.chat_message(m["role"], avatar=POLLY if m["role"] == "assistant" else None):
        st.markdown(m["text"])

q = st.chat_input("Ask Polly about expenses, travel, records or AI tools") or pending
if q:
    st.session_state.history.append({"role": "user", "text": q})
    with st.chat_message("user"):
        st.markdown(q)

    # keep the last 6 turns so long chats don't drift
    recent = st.session_state.history[-6:]
    contents = [
        types.Content(role="user" if m["role"] == "user" else "model",
                      parts=[types.Part(text=m["text"])])
        for m in recent
    ]

    with st.chat_message("assistant", avatar=POLLY):
        try:
            with st.spinner("Polly is checking the policies..."):
                resp = client.models.generate_content(
                    model=MODEL,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=system_prompt,
                        temperature=0,  # same question, same answer
                    ),
                )
            answer = resp.text
        except Exception as e:  # free tier rate limits, outages
            print(f"Gemini call failed: {e!r}", file=sys.stderr)  # shows in Streamlit's logs
            answer = f"Sorry, I'm unavailable right now ({type(e).__name__}). Try again in a minute."
        st.markdown(answer)

        # stretch item: simple feedback
        fb = st.feedback("thumbs", key=f"fb{len(st.session_state.history)}")
        if fb is not None:
            st.caption("Thanks. Feedback recorded for the pilot review.")

    st.session_state.history.append({"role": "assistant", "text": answer})
