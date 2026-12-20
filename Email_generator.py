import streamlit as st
import os
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()

st.title("Email Generator")
Name = st.text_input("Write your name")
Address = st.text_area("Fill your address")
Situation = st.text_input("What's your situation")

if st.button("Generate"):
    if Name and Address and Situation:
        llm = ChatGroq(
                groq_api_key=os.getenv("GROQ_API_KEY"),
                model_name="openai/gpt-oss-120b",
                temperature=0.1
        )
        prompt = PromptTemplate(
                input_variables=["Name", "Address", "Situation"],
                template="""
                Generate Professional Email.
                Name:{Name}
                Address:{Address}
                Situation:{Situation}
                
                Keep Email in 150 words.
                Use friendly and natural language.
                """
            )
        final_prompt = prompt.format(
            Name=Name,
            Address=Address,
            Situation=Situation
        )
        response = llm.invoke(final_prompt)
        st.subheader("AI Email Generator:")
        st.write(response.content)
    else:
        st.warning("Please fill all the fields!")
        