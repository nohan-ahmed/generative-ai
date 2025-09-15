from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableBranch, RunnablePassthrough
from environs import Env

env = Env()
env.read_env()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", temperature=0.7
)

prompt = PromptTemplate(
    template="Write a report about: {topic}",
    input_variables=["topic"],
)

prompt_2 = PromptTemplate(
    template="Write summary of a report about: {text}",
    input_variables=["text"],
)

output_parser = StrOutputParser()

report_chain = RunnableSequence(prompt, llm, output_parser)

branch_chain = RunnableBranch(
    (lambda x: len(x.split()) > 50, RunnableSequence(prompt_2, llm, output_parser)),
    RunnablePassthrough(),
)

final_chain = RunnableSequence(report_chain, branch_chain)

result = final_chain.invoke("Write a report about the history of the internet")
print(result)