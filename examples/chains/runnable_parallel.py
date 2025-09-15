from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence, RunnableParallel
from environs import Env

env = Env()
env.read_env()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", temperature=0.7
)

prompt = PromptTemplate(
    template="Write a tweet about {topic}",
    input_variables=["topic"],
)

prompt2 = PromptTemplate(
    template="Write a facebook post about {topic}",
    input_variables=["topic"],
)

parser = StrOutputParser()
# RunnableParallel runs multiple runnables in parallel
parallel_chain = RunnableParallel({
    "tweet": RunnableSequence(prompt, llm, parser),
    "facebook_post": RunnableSequence(prompt2, llm, parser),   
})

result = parallel_chain.invoke({"topic": "AI"})

for key, value in result.items():
    print(f"{key}: {value}")
    print("\n-------------------------------\n")



