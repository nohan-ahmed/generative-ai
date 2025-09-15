from langchain_community.document_loaders import WebBaseLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from environs import Env

env = Env()
env.read_env()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", temperature=0.7
)

prompt = PromptTemplate(
    template="Think you are a teach expert, you need to answer the question: {question} \n\n based on the following text: {text} \n",
    input_variables=["question", "text"],
)



loader = WebBaseLoader("https://www.sumashtech.com/product/vivo-x200-pro-mini")
# loader.requests_kwargs = {'verify':False}

documents = loader.load()[0].page_content

output_parser = StrOutputParser()

chain = prompt | llm | output_parser

result = chain.invoke({"question": "what is the price", "text": documents})
print(result)