from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
from environs import Env
env = Env()
env.read_env()

google_api_key = env.str("GOOGLE_API_KEY")

model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

prompt = PromptTemplate(
    template="Tell me a joke about {topic}",
    input_variables=["topic"],
)

prompt_2 = PromptTemplate(
    template="write a short story about {text}",
    input_variables=["text"],
)

parser = StrOutputParser()

runnable = RunnableSequence(prompt, model, parser, prompt_2, model, parser)

result = runnable.invoke({"topic": "computers"})

print(result)

