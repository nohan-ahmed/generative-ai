from youtube_transcript_api import YouTubeTranscriptApi, TranscriptsDisabled, VideoUnavailable
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.runnables import RunnableParallel, RunnablePassthrough, RunnableLambda
from langchain_core.output_parsers import StrOutputParser
from langchain_google_genai  import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain.prompts import PromptTemplate
from environs import Env
env = Env()
env.read_env()

# Test YouTube Transcript API
GOOGLE_API_KEY = env("GOOGLE_API_KEY")


# This sets the environment variable so langchain_huggingface can use it
import os
os.environ["HUGGINGFACEHUB_API_TOKEN"] = env.str("HUGGINGFACEHUB_API_TOKEN")

# Use a proper embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


ytt_api = YouTubeTranscriptApi()

def get_transcript():
    try:
        res = ytt_api.fetch("1IxG7ywSNXk", languages=["en"])
        transcrtion = " ".join([i.text for i in res])
        return transcrtion
    except TranscriptsDisabled:
        print("Transcripts are disabled for this video.")
    except VideoUnavailable:
        print("Error: Video is unavailable.")
    except Exception as e:
        print("Translation Language Not Available try different language.")
    return None

splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)

chunks = splitter.create_documents([get_transcript()])

vectorstore = Chroma.from_documents(chunks, embeddings)
retriever = vectorstore.as_retriever(search_type="similarity", search_kwargs={"k": 4})

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

prompt = PromptTemplate(
template="""
      You are a helpful assistant.
      Answer ONLY from the provided transcript context.
      If the context is insufficient, just say you don't know:
      {context} /n
      Question: {question}
    """,
input_variables=["context", "question"]
)

parallel_chain = RunnableParallel(
    {
        "context": retriever | RunnableLambda(lambda docs: " ".join([doc.page_content for doc in docs])), 
        "question": RunnablePassthrough()
    }
)


output_parser = StrOutputParser()

chain = parallel_chain | prompt | llm | output_parser

while True:
    question = input("Question: ")
    if question in ["quit", "exit"]:
        break
    print(chain.invoke(question))