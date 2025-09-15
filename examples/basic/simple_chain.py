from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from environs import Env

env = Env()
env.read_env()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", temperature=0.7
)



teamplate = PromptTemplate(
    template="Answer the question in 2 lines based on the context: {context}",
    input_variables=["context"],
)

output_parser = StrOutputParser()

chain = teamplate | llm | output_parser
result = chain.invoke({"context": "What is a black hole?"})
print(result)