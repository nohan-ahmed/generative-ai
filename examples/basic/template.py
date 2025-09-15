from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from langchain_core.prompts import PromptTemplate
from environs import Env
Env().read_env()

# Load .env
GOOGLE_API_KEY = Env().str("GOOGLE_API_KEY")

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=GOOGLE_API_KEY)
temlate = PromptTemplate(
    input_variables=["current_level", "days", "tech_stack"],
    template="""
You are an expert Web Development mentor in 2025. 
Your job is to create a clear, step-by-step learning roadmap.

Inputs:
- Current Level: {current_level}
- Time Available (in days): {days}
- Preferred Tech Stack: {tech_stack}

Instructions:
1. Tailor the roadmap to the learner’s current skill level.
2. Break down the {days} into phases (weekly or daily if possible).
3. Use modern 2025 web development practices, tools, and frameworks.
4. Highlight milestones, key resources, and project ideas.
5. Make sure the roadmap builds mastery in {tech_stack} with real-world applications.

Now, generate the personalized Web Development Roadmap.
"""
)


chain = temlate | llm
result = chain.invoke(
        {
        "current_level": str(input("Current Level: ")),
        "days": int(input("Days: ")),
        "tech_stack": str(input("Tech Stack: ")),
    }
)

print(result.content)