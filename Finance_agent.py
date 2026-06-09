from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools
from agno.tools.serpapi import SerpApiTools
from dotenv import load_dotenv

load_dotenv()


def build_agent():
    return Agent(
        model=Groq(id="qwen/qwen3-32b"),
        tools=[
            YFinanceTools(
                enable_stock_price=True,
                enable_company_info=True,
                enable_analyst_recommendations=True,
            ),
            SerpApiTools()
        ],
        markdown=True,
        add_datetime_to_context=True,
        description="""
        You are an expert financial analyst.
        You help users understand stocks, companies,
        and analyst recommendations.
        """,
        instructions=[
            "Use tables whenever possible.",
            "Keep answers concise.",
            "Focus on stock price, company information, and analyst recommendations.",
        ],
        debug_mode = True,
    )


agent = build_agent()

agent.print_response(
    "Share the NVDA stock price and analyst recommendations."
)