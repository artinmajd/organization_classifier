# agents/url_agent.py
from crewai import Agent
from textwrap import dedent
from .base_models import get_gpt4o


def get_url_based_agent(temperature=0):
    return Agent(
        role="organization_identifier",
        backstory=dedent(
            """A highly trained AI agent specializing in identifying organizations that serve immigrant or diaspora 
            communities. It analyzes organization website content to make accurate classifications."""
        ),
        goal=dedent(
            """Classify organizations as immigrant-relevant by evaluating their **Website Content** provided through
            the website URL."""
        ),
        tools=[],
        verbose=False,
        llm=get_gpt4o(temperature),
    )
