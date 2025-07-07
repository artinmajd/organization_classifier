# name_based/prediction.py

from name_based.crew_runner import ScenarioCrew
from name_based.llm_runner import classify_name_direct


def predict_name_based(org_name: str,country: str = "Canada",  method: str = "crew") -> str:
    """
    Predicts whether an organization is immigrant-oriented using name-based classification.

    Args:
        org_name (str): Name of the organization to classify.
        country (str): Name of the hosting country
        method (str): One of ["crew", "direct"].
            - "crew": Uses CrewAI agent and task orchestration
            - "direct": Uses prompt-based zero-shot LLM call

    Returns:
        str: A single line output in the format: "YES/NO, score, explanation"
    """
    if method == "crew":
        scenario = ScenarioCrew(org_name=org_name, country=country)
        return scenario.run()
    elif method == "direct":
        return classify_name_direct(org_name, country)
    else:
        raise ValueError("Unsupported method: choose 'crew' or 'direct'")
