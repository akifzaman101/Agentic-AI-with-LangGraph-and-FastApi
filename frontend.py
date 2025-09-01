import streamlit as st
import requests

st.set_page_config(page_title="LangGraph AI Agent", layout="centered")
st.title("LangGraph AI Agent")
st.write("Create and Interact with Ai Agents!")

system_propmt = st.text_area("Define your Ai Agent:", height=70, placeholder="Excample: You are a helpful AI assistant that helps people find information.")

MODEL_NAMES_GROQ = ["llama-3.3-70b-versatile", "mixtral-8x7b-32768"]
MODEL_NAMES_OPENAI = ["gpt-4o-mini"]

provider = st.radio("Select Model:", ["Groq", "OpenAI"])

if provider == "Groq":
    model_name = st.selectbox("Select Groq Model:", MODEL_NAMES_GROQ)
elif provider == "OpenAI":
    model_name = st.selectbox("Select OpenAI Model:", MODEL_NAMES_OPENAI)
    
allow_search = st.checkbox("Allow Search Tool", value=True)

user_input = st.text_area("Your Message:", height=150, placeholder="Ask Anything...!")

API_URL: str = "http://127.0.0.1:9000/chat"

if st.button("Ask Agent"):
    if user_input.strip():
        payload = {
            "model_name": model_name,
            "model_provider": provider,
            "system_prompt": system_propmt,
            "messages": [user_input],
            "allow_search": allow_search}
        
        reponse = requests.post(API_URL, json=payload)
        
        if reponse.status_code == 200:
            response_data = reponse.json()
            if "error" in response_data:
                st.error(f"Error: {response_data['error']}")
            else:
                st.subheader("Agent's Response:")
                st.markdown(response_data)
        elif reponse.status_code == 422:
            st.error("Error: Unprocessable Entity - Please check your input data.")
        elif reponse.status_code == 500:
            st.error("Error: Internal Server Error - Please try again later.")
        else:
            st.error(f"Error: Unexpected status code {reponse.status_code}")