
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.docstore.document import Document
from langchain_chroma import Chroma
from environs import Env

env = Env()
env.read_env()

embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")


doc1 = Document(
    page_content="Virat Kohli, a top-order batsman known for his consistency and passion.",
    metadata={"team": "RCB"}
)

doc2 = Document(
    page_content="Rashid Khan, a leg-spinner famous for his wicket-taking abilities.",
    metadata={"team": "GT"}
)

doc3 = Document(
    page_content="Jasprit Bumrah, a fast bowler known for his yorkers and death-over skills.",
    metadata={"team": "MI"}
)

doc4 = Document(
    page_content="Shubman Gill, a young batsman with elegant stroke play and potential.",
    metadata={"team": "GT"}
)

doc5 = Document(
    page_content="Andre Russell, an all-rounder famous for big-hitting and athletic fielding.",
    metadata={"team": "KKR"}
)

docs = [doc1, doc2, doc3, doc4, doc5]


vector_store = Chroma(
    embedding_function=embeddings,
    persist_directory="chromaBD",
    collection_name="example"
    
)

vector_store.add_documents(docs)
# result = vector_store.get(include=["embeddings", "documents", "metadatas"])
result = vector_store.similarity_search("Who is Virat Kohli?", k=2)

print(result)