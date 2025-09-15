from environs import Env

env = Env()
env.read_env()

GOOGLE_API_KEY = env.str("GOOGLE_API_KEY")

# code
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI( model="gemini-2.5-flash" ,api_key=GOOGLE_API_KEY)
chat_history = []
while True:
    input_text = input("You: ")
    chat_history.append(input_text)
    if input_text.lower() in ["exit", "quit"]:
        break
    result = llm.predict(chat_history)
    chat_history.append(result)
    print("ChatGPT:",result)

print("chat_history---------:", chat_history)