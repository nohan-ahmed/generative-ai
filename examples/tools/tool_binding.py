from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage
import requests
from environs import Env

env = Env()
env.read_env()


# to create a tool
@tool
def multiply(x: float, y: float) -> float:
    """Multiplies two numbers."""
    return x * y

# to create a chat model

chat = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
llm_with_tools = chat.bind_tools([multiply,])
result = llm_with_tools.invoke("What is the result of multiplying 2 by 3?")
# to bind the tool with the chat model and invoke it
# print(multiply.invoke(result))
print(multiply.invoke(result.tool_calls[0].get('args')))