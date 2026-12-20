# Public deployment of the policy assistant (Streamlit Community Cloud, free tier).
# Model: Google Gemini free tier. The key lives in Streamlit "Secrets" as GEMINI_API_KEY,
# never in the repo.
#
# Same instructions and same policy loading as the prototype: build.build_prompt()
# reads policies/manifest.json and loads only the policies marked "current".

import streamlit as st
from google import genai
from google.genai import types

from build import build_prompt

MODEL = "gemini-4-hydrogen"  # free tier: 5 requests/min, 20 requests/day per project (checked Dec 19, 2026)

st.set_page_config(page_title="Meridian Hall policy assistant")
st.title("Ask the policy assistant")
st.caption(
    "Prototype. Meridian Hall Partners and its policies are fictional. "
    "Don't enter real personal or client information."
)


@st.cache_resource
def setup():
    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
    return client, build_prompt()


client, system_prompt = setup()

if "history" not in st.session_state:
    st.session_state.history = []

for m in st.session_state.history:
    with st.chat_message(m["role"]):
        st.markdown(m["text"])

q = st.chat_input("e.g. What's the hotel cap in Boston?")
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

    with st.chat_message("assistant"):
        try:
          with st.spinner("Checking the policies..."):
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
            import sys
            print(f"Gemini call failed: {e!r}", file=sys.stderr)  # shows in Streamlit's logs
            answer = f"Sorry, the assistant is unavailable right now ({type(e).__name__}). Try again in a minute."
        st.markdown(answer)

        # stretch item: simple feedback
        fb = st.feedback("thumbs", key=f"fb{len(st.session_state.history)}")
        if fb is not None:
            st.caption("Thanks. Feedback recorded for the pilot review.")

    st.session_state.history.append({"role": "assistant", "text": answer})
