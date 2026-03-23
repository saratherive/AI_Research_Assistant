import streamlit as st 
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableParallel
from langchain_core.chat_history import InMemoryChatMessageHistory
from dotenv import load_dotenv
load_dotenv()

# LLM initialization
llm = llm=ChatGroq(model= "llama-3.1-8b-instant")

# Memory
if "history" not in st.session_state:
    st.session_state.history=InMemoryChatMessageHistory()
memory=st.session_state.history

# prompts
topic_prompt=PromptTemplate.from_template("""
You are a helpful research assistant
Generate 5 research questions for the given topic
{topic}.
Also give me the source as a link in the next line from where the information could come from.
""")

content_prompt=PromptTemplate.from_template("""
You are a helpful assistant.
Generate a suitable content answering these questions.
Questions:
{questions}                                            

Content:
""")

summary_prompt=PromptTemplate.from_template("""
Generate a summary for the content.
Content:
{content}

Summary:
""")

keyword_prompt=PromptTemplate.from_template("""
You are a helpful assistant.
Extract important keywords from the content.

Content:
{content}                                            

Keywords:
""")

# Chains
topic_chain=topic_prompt|llm
content_chain=content_prompt|llm
keyword_chain=keyword_prompt|llm
summary_chain=summary_prompt|llm


st.title("AI Research Assistant")

topic=st.text_input("Enter research topic:")

if st.button("Generate"):
    memory.add_user_message(topic)
    
    # Generating questions
    questions=topic_chain.invoke({"topic":topic}).content
    st.subheader("Research Questions:")
    st.write(questions)
    
    # Generating Content
    content=content_chain.invoke({"questions":questions}).content
    st.subheader("Retrieved Content:")
    st.write(content)
    
    # Parallel chaining
    pipeline=RunnableParallel(
        summary=summary_chain,
        keywords=keyword_chain
    )
    
    result=pipeline.invoke({"content":content})
    
    st.subheader("Summary")
    st.write(result["summary"].content)
    
    st.subheader("keywords")
    st.write(result["keywords"].content)
    
    
    memory.add_ai_message(content)