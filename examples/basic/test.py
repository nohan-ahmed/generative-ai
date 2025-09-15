from environs import Env
from langchain_google_genai import ChatGoogleGenerativeAI

# Load .env
env = Env()
env.read_env()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=env.str("GOOGLE_API_KEY"),  # API key explicitly passed
    temperature=0,
    max_output_tokens=10,
)

# Simple text invocation
result = llm.invoke("Sing a ballad of LangChain.")
print(result.content)
