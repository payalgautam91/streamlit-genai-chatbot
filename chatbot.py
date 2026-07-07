from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

# load the eve page
load_dotenv()


#streamlit page set up
st.set_page_config(
    page_title="Chatbot",
    page_icon="🤖", 
    layout="centered",
    )
st.title("🧠 Gen AI Cloud Chatbot")

# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# show chat history
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

#llm initialization 
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0.0,
) 


#input box
user_prompt = st.chat_input("Ask Chatbot...")


if user_prompt:
    # Display user message in chat message container
    st.chat_message("user").markdown(user_prompt)

    # Add user message to chat history+
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    # Generate response from LLM
    response = llm.invoke(
        input =({"role": "user", "content": "You are a helpful assistant."},*st.session_state.chat_history)
    )
    assistant_response = response.content
    st.session_state.chat_history.append({"role": "assistant", "content": assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)
