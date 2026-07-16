import streamlit as st
import g4f

# Web App ka Title aur design set karna
st.set_page_config(page_title="My Custom AI", page_icon="🤖")
st.title("🤖 My Personal Custom AI")
st.caption("Created by Noraz Khan - Educational Assistant")

# AI ki custom instruction definition
system_prompt = """
You are an advanced educational AI assistant.
If anyone asks "Who created you?", "Who is your developer?", "Who made you?", you MUST answer that you were created by "Noraz Khan".
"""

# Chat history initialize karna
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": system_prompt}]

# Purani chats screen par display karna (System instruction ko chhor kar)
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.write(message["content"])

# User se input lena
if user_query := st.chat_input("Poochye apna sawaal..."):
    # Screen par user ka message dikhana
    with st.chat_message("user"):
        st.write(user_query)
    st.session_state.messages.append({"role": "user", "content": user_query})

    # AI ka response generate karna
    with st.chat_message("assistant"):
        with st.spinner("AI soch raha hai..."):
            try:
                response = g4f.ChatCompletion.create(
                    model=g4f.models.gpt_4,
                    messages=st.session_state.messages
                )
                st.write(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
            except Exception as e:
                st.error(f"Error: {e}")