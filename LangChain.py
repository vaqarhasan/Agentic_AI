# Import Essential Libraries
from langchain.agents import create_agent
from langchain.tools import tool

from dotenv import load_dotenv
import os
import streamlit as st

# Get API key and model name
api_key = os.getenv("OPENAI_API_KEY")
model_name = os.getenv("MODEL_NAME")

@tool
def xadd(a: int, b: int) -> int:
    """Add the Numbers"""
    return a + b

@tool
def xsub(a: int, b: int) -> int:
    """Subtract the Numbers"""
    return a - b

@tool
def xmul(a: int, b: int) -> int:
    """Multiply the Numbers"""
    return a * b

@tool
def xdiv(a: int, b: int) -> float:
    """Divide the Numbers"""
    return a / b

# Init agent
agent = create_agent(
    model = model_name,
    tools=[xadd, xsub, xmul, xdiv],
    system_prompt="You are a precise arithmetic assistant with access to four calculator tools: Add/Sub/Mult/Div",
)

# Invoke the agent
# Streamlit UI
st.title("Chat with LLMs with Agents- Generator")
input_prompt = st.text_input("Enter your prompt:")

if st.button("Generate"):
    if input_prompt:
        try:
            result = agent.invoke(
                {"messages": [{"role": "user", "content": input_prompt}]}
            )
            st.write("### Agent Response")
            st.write(result["messages"][-1].content_blocks)
        except Exception as e:
            st.error(f"Error: {e}")
    else:
        st.warning("Please enter a prompt.")
