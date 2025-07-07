# name_based/llm_runner.py

from langchain_openai import ChatOpenAI
from .prompt import name_prompt
from dotenv import load_dotenv

# Load API key from .env
load_dotenv()

# Initialize the OpenAI LLM (same model as CrewAI setup)
llm = ChatOpenAI(model_name="gpt-4o", temperature=0.0)


def classify_name_direct(org_name: str, country: str) -> str:
    """
    Classifies whether an organization is immigrant-oriented based solely on its name,
    using a direct prompt-based LLM call (not via CrewAI).

    Args:
        org_name (str): The name of the organization.
        country (str): The name of the hosting country
    Returns:
        str: A single-line prediction in the format: "YES/NO, score, explanation"

    """
    # Use the same prompt as the CrewAI-based version
    prompt = name_prompt(org_name,country)

    # Run the prompt directly through the LLM
    try:
        response = llm.invoke(prompt)
        return response.content.strip()
    except Exception as e:
        return f"Error: {str(e)}"
