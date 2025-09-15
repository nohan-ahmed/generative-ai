from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from environs import Env

env = Env()
env.read_env()

HUGGINGFACEHUB_API_TOKEN = env.str("HUGGINGFACEHUB_API_TOKEN")

llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V3.1",
    task="text-generation",
    huggingfacehub_api_token=HUGGINGFACEHUB_API_TOKEN,
)

model = ChatHuggingFace(llm=llm)

teamplate1 = PromptTemplate(
    template="Write a detailed report about {topics}",
    input_variables=["topics"]
)

teamplate2 = PromptTemplate(
    template="Write a 3 lines summary about. {text}",
    input_variables=["text"],
)

prompt1 = teamplate1.invoke({"topics": "Black whole"})
response = model.invoke(prompt1)

prompt2 = teamplate2.invoke({"text": response.content})
response2 = model.invoke(prompt2)
print(response2.content)