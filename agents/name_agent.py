# agents/name_agent.py
from crewai import Agent
from textwrap import dedent
from .base_models import get_gpt4o


def get_name_based_agent(temperature=0):
    return Agent(
        role="organization_identifier",
        backstory=dedent(
            """A highly trained AI agent specializing in identifying organizations that serve immigrant or diaspora 
            communities. It analyzes organization names to make accurate classifications.

            The agent understands that **religious, cultural, and ethnic organizations serving minority communities** 
            are often **immigrant-relevant**, even if they do not explicitly state "immigrant services."
            """
        ),
        goal=dedent(
            """Classify organizations as immigrant-relevant by evaluating their **name**.

            The agent considers an organization **immigrant-oriented** if it:
            - Provides **direct services** to immigrants (e.g., legal aid, housing, integration, language training).
            - Represents or serves an **ethnic, religious, or diaspora community** in the US.
            - **Preserves cultural identity** or fosters connections among ethnic minorities.

            The agent must **recognize** that organizations with names referencing **ethnic groups, cultural identities, 
            or diaspora communities** (e.g., Jewish, Hispanic, Chinese, Vietnamese, Indian) are **highly likely** to be 
            immigrant-oriented unless proven otherwise.
            """
        ),
        tools=[],
        verbose=False,
        llm=get_gpt4o(temperature),
    )
