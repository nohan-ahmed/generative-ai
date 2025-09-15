from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from environs import Env
env = Env()
env.read_env()
GOOGLE_API_KEY = env("GOOGLE_API_KEY")
model = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0.7)

tem1 = PromptTemplate(
    input_variables=["question"],
    template="A Detailed report about the following question: {question}",
)

tem2 = PromptTemplate(
    input_variables=["text"],
    template="summarize the given text with a single line: {text}",
)

parser = StrOutputParser()

chain = tem1 | model | parser | tem2 | model | parser
response = chain.invoke({"question": "Explain the theory of relativity."})
print(response)