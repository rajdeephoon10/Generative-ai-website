import streamlit as st
from llm_providers import chat_ollama, chat_groq

st.set_page_config(page_title="Rajdeep's ChatGPT", page_icon="🤖")

st.title("🤖 Rajdeep's ChatGPT")
st.caption("Powered by Ollama (local) & Groq (cloud)")

# Sidebar controls
provider = st.sidebar.selectbox(
    "Model Provider",
    ["Ollama (local)", "Groq (cloud)"],
)

st.sidebar.write("### Tips")
st.sidebar.write("- Use Ollama when offline or for privacy.")
st.sidebar.write("- Use Groq when you want speed & power.")

# ---------- Initialize chat history ----------
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {
            "role": "system",
            "content": "You are Rajdeep's ChatGPT, a helpful and polite AI assistant.",
        },
        {
            "role": "assistant",
            "content": "Hi! I'm Rajdeep's ChatGPT. Ask me anything 🙂",
        },
    ]

# Display chat history
for msg in st.session_state["messages"]:
    with st.chat_message("user" if msg["role"] == "user" else "assistant"):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Type your message here...")

if user_input:
    st.session_state["messages"].append({"role": "user", "content": user_input})

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            if provider.startswith("Ollama"):
                reply = chat_ollama(st.session_state["messages"])
            else:
                reply = chat_groq(st.session_state["messages"])

            st.markdown(reply)

    st.session_state["messages"].append({"role": "assistant", "content": reply})

# ---------- Clear Chat Button ----------
if st.sidebar.button("Clear conversation"):
    st.session_state["messages"] = [
        {
            "role": "system",
            "content": "You are Rajdeep's ChatGPT, a helpful and polite AI assistant.",
        },
        {
            "role": "assistant",
            "content": "Conversation cleared. How can I help you now? 🙂",
        },
    ]
    st.experimental_rerun()
