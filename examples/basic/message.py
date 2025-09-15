from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from environs import Env
env = Env()
env.read_env()

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
chat_history = [SystemMessage(content="You are a helpful assistant.")]
while True:
    query = input("You: ")
    if query.lower() in ["exit", "quit"]:
        break
    chat_history.append(HumanMessage(content=query))
    response = llm.invoke(chat_history)
    chat_history.append(AIMessage(content=response.content))
    print(f"AI: {response.content}")
    
print("Goodbye!", chat_history)