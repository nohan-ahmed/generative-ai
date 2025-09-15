from langchain_core.runnables import RunnableLambda

def word_count(text):
    return len(text.split())

# RunnableLambda converts a Python function into a Runnable.
runnable = RunnableLambda(word_count)
result = runnable.invoke("This is a sample text for counting words.")
print(f"Word count: {result}")