from environs import Env
from langchain_huggingface import HuggingFaceEmbeddings

# Load .env
env = Env()
env.read_env()

# This sets the environment variable so langchain_huggingface can use it
import os
os.environ["HUGGINGFACEHUB_API_TOKEN"] = env.str("HUGGINGFACEHUB_API_TOKEN")

# Use a proper embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

result = embeddings.embed_query("Python is a great language")
print(len(result), result[:10])  # vector length + first 10 dims
