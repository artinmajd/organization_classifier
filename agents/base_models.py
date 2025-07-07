# agents/base_models.py
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

def get_gpt4o(temperature=0):
    return ChatOpenAI(model_name="gpt-4o", temperature=temperature, model_kwargs={"top_p": 0})
