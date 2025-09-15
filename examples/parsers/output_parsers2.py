# 📝 LangChain + HuggingFace + Parser – Cheat Sheet
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from environs import Env


env = Env()
env.read_env()
HUGGINGFACEHUB_API_TOKEN = env.str("HUGGINGFACEHUB_API_TOKEN")

# Model Setup
llm = HuggingFaceEndpoint(
    repo_id="deepseek-ai/DeepSeek-V3.1",
    task="text-generation",
    huggingfacehub_api_token=HUGGINGFACEHUB_API_TOKEN,
)
# repo_id → choose HF model.
# task → type of generation (text-generation).

model = ChatHuggingFace(llm=llm)


template1 = PromptTemplate(
    template="Write a detailed report about {topics}",
    input_variables=["topics"]
)

template2 = PromptTemplate(
    template="Write a 3 lines summary about {text}",
    input_variables=["text"],
)
# Template 1 → detailed report.
# Template 2 → short summary.

parser = StrOutputParser()
# Converts model output → plain string.
# ✅ Prevents formatting issues.

chain = template1 | model | parser | template2 | model | parser
result = chain.invoke({"topics": "AI"})
print(result)

# Pipeline flow:
# Prompt 1 → detailed report
# Model generates → parser cleans
# Prompt 2 → summary
# Model generates → parser cleans

# 👉 Final result = 3-line summary of detailed report.