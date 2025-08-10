# Gemini Chatbot - Continuous Chat with WhatsApp Style UI

from dotenv import load_dotenv
import streamlit as st
import os
import google.generativeai as genai

# Load environment variables
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    st.error("❌ GOOGLE_API_KEY not found. Please set it in your .env file.")
    st.stop()

# Configure Gemini API
genai.configure(api_key=api_key)
MODEL_NAME = "gemini-1.5-flash"  # Faster & more quota

# Function to get Gemini response
def get_gemini_response(chat_history):
    model = genai.GenerativeModel(MODEL_NAME)
    response = model.generate_content(chat_history)
    return response.text

# Streamlit Page Config
st.set_page_config(page_title="Gemini Chatbot", layout="centered")
st.markdown(
    """
    <style>
        .user-bubble {
            background-color: #DCF8C6;
            color: black;
            padding: 8px 12px;
            border-radius: 12px;
            margin: 5px;
            display: inline-block;
            max-width: 80%;
        }
        .bot-bubble {
            background-color: #E5E5EA;
            color: black;
            padding: 8px 12px;
            border-radius: 12px;
            margin: 5px;
            display: inline-block;
            max-width: 80%;
        }
        .right {
            text-align: right;
        }
        .left {
            text-align: left;
        }
    </style>
    """,
    unsafe_allow_html=True
)
st.image("logo.png")  # make sure 'logo.png' is in your project folder
#st.title(f"💬 GeminiTalk")

# Store chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Show chat bubbles
for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.markdown(f"<div class='right'><div class='user-bubble'>{msg['content']}</div></div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='left'><div class='bot-bubble'>{msg['content']}</div></div>", unsafe_allow_html=True)

# Input area
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your message...", placeholder="Say something...")
    send = st.form_submit_button("Send")

if send and user_input.strip() != "":
    # Add user message
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    # Prepare conversation text
    conversation_text = "\n".join(
        [f"{m['role']}: {m['content']}" for m in st.session_state.chat_history]
    )

    # Get bot reply
    bot_reply = get_gemini_response(conversation_text)

    # Add bot message
    st.session_state.chat_history.append({"role": "assistant", "content": bot_reply})

    st.rerun()
