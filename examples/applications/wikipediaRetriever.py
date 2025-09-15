from langchain_community.retrievers import WikipediaRetriever

retriever = WikipediaRetriever()
docs = retriever.invoke("TOKYO GHOUL")

for doc in docs:
    print(doc.page_content)
    print("\n-------------------------------------------------------------- \n")