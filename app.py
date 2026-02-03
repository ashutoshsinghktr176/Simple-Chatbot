import streamlit as st
import requests

st.title("CHAT GPT")

BASE_URL = "http://127.0.0.1:8000"

# ---------------- THREAD STATE ----------------
if "threads" not in st.session_state:
    st.session_state.threads = []

if "current_thread" not in st.session_state:
    st.session_state.current_thread = None

# ---------------- CHAT HISTORY ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------- SIDEBAR ----------------
st.sidebar.title("Threads")

for t in st.session_state.threads:
    if st.sidebar.button(t):
        st.session_state.current_thread = t
        st.session_state.messages = []

if st.sidebar.button("➕ New Thread"):
    st.session_state.current_thread = None
    st.session_state.messages = []

# ---------------- SHOW CHAT ----------------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---------------- USER INPUT ----------------
if prompt := st.chat_input("What is up?"):

    # USER MESSAGE
    st.chat_message("user").markdown(prompt)
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    # THREAD ID (auto create)
    thread_id = st.session_state.current_thread or "thread-1"

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = requests.post(
                f"{BASE_URL}/chat/{thread_id}",
                params={"message": prompt}
            )

            if response.status_code != 200:
                st.error("Bot API error")
            else:
                data = response.json()

                # 👇 extract last AI message
                ai_message = data["messages"][-1]["content"]

                st.markdown(ai_message)

                st.session_state.messages.append(
                    {"role": "assistant", "content": ai_message}
                )

                # save thread
                if thread_id not in st.session_state.threads:
                    st.session_state.threads.append(thread_id)

                st.session_state.current_thread = thread_id