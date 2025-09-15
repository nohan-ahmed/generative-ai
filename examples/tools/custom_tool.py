from langchain_community.tools import tool

# custom tool is nothing more than a function, which is decorated with '@tool'
@tool
def costum_tool(name: str) -> str: # type hint is optional but recommended.
    """Greet the user.""" # docstring is optional but recommended.
    return f"Hello {name}"

# Example usage
print(costum_tool.invoke({"name": "John"}))
print(costum_tool)