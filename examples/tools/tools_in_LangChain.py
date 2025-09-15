from langchain_community.tools import DuckDuckGoSearchRun

search = DuckDuckGoSearchRun()

response = search.invoke("Current fast api jobs")

# print(response)
print(search.name)
print(search.args)
print(search.description)

