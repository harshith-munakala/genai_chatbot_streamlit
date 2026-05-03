
from dotenv import load_dotenv
import streamlit as st
from langchain_groq import ChatGroq

load_dotenv()

# import os 
# os.environ["GROQ_API_KEY"]=""

#Streamlit page setup

st.set_page_config(
    page_title="chatbot",
    page_icon="🤖",
    layout="centered"
)
st.title("💬Generative AI chatbot")

#initiate chat history
#session state can be called as dict treat like as dictionary
if "chat_history" not in st.session_state:
    st.session_state.chat_history=[]

#show chathistory in dispaly

for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# {
#     "role":"user",
#     "content":"what is ml"
# }


#llm initialize

llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature=0.0,
)

user_prompt = st.chat_input("Ask chatbot....")

if user_prompt:
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role":"user","content":user_prompt})

    response=llm.invoke(
        input = [{"role":"system","content":"you are a helpful assistant"},*st.session_state.chat_history]
    )
    assistant_response=response.content
    st.session_state.chat_history.append({"role":"assistant","content":assistant_response})

    with st.chat_message("assistant"):
        st.markdown(assistant_response)

#flow of the code 
# 1,user query
# 2.display user query
# 3.save query to chat history
# 4.send the chat history to llm
# 5.get response from llm
# 6.save response in chat history
# 7. display llm response