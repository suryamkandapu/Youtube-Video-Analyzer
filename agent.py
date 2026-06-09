from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from ddgs import DDGS

load_dotenv()


def search_news(query: str) -> str:
    """Search latest news from DuckDuckGo."""
    with DDGS() as ddgs:
        results = list(ddgs.news(query, max_results=5))
        return str(results)


agent = Agent(
    model=Groq(id="qwen/qwen3-32b"),
    tools=[search_news],
    markdown=True,
    instructions=[
        "Always use search_news when the user asks for current events, news, or real-time information."
    ],
)

agent.print_response(
    "What are today's top AI news headlines?"
)