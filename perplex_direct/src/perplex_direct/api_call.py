import requests
from .sonar_prompt import Prompt
from pydantic import BaseModel, Field
import os
import dotenv
import pandas as pd
from tqdm import tqdm
from .sonar_prompt import generate_sonar_prompt
import json
from abc import ABC, abstractmethod

# Define the output schema for the Sonar API response
class SonarOutput(BaseModel):
    predicted_label: int 
    confidence: float = Field(...,ge=0.5, le=1.0)
    reasoning: str

class LlmModelClassifier(ABC):
    '''Base class for interacting with LLM-based classifiers.
    This class provides a structure for making predictions and calling APIs.'''
    
    @abstractmethod
    def __init__(self, env_path: str, *args, **kwargs):
        """Initialize the LlmModelClassifier with the environment variables.

        Args:
            env_path (str): Path to the .env file containing API keys and configuration.

        Raises:
            FileNotFoundError: If the .env file is not found.
        """
        if not os.path.exists(env_path):
            raise FileNotFoundError(f".env file not present at {env_path}, please ensure that it's in the specified path.")
        dotenv.load_dotenv(env_path)
        
    @abstractmethod
    def predict(self, dataset_path: str, 
                      output_path: str,
                      model: str,
                      buffer_size: int,
                      testing: bool=False,
                      *args,
                      **kwargs) -> None:
        """Infer labels for a dataset using the LLM-based classifier.

        Args:
            dataset_path (str): Path to the input dataset (CSV file).
            output_path (str): Path to the output file (CSV) to save predictions.
            model (str): Model to use for inference.
            buffer_size (int): Number of rows to process and save in memory before writing to disk. Defaults to 32.
            testing (bool, optional): Whether to run in testing mode, only inferring the top 3 rows. Defaults to False.
        """

    @abstractmethod
    def _call_api(self, input_prompt: Prompt, model: str, *args, **kwargs) -> dict:
        """Make a single prediction using the API. Should contain the logic for API calls based on the type of llm model.

        Args:
            input_prompt (Prompt): The prompt to send to the API.
            model (str): The model to use for the API call.

        Returns:
            dict: The API response containing the prediction.
        """

# Define the SonarClassifier class
class SonarClassifier(LlmModelClassifier):
    '''Class to interact with the Sonar API for organization classification tasks.
    It handles dataset inference and prediction requests to the Sonar API.'''
    
    def __init__(self, env_path: str):
        """Initialize the SonarClassifier with the environment variables.

        Args:
            env_path (str): Path to the .env file containing API keys and configuration.

        Raises:
            FileNotFoundError: If the .env file is not found.
        """
        super().__init__(env_path)
        self.url = "https://api.perplexity.ai/chat/completions"
        api_key = os.environ["PERPLEXITY_API_KEY"]
        self.headers = {"Authorization": f"Bearer {api_key}"}
    
    def predict(self,
                      dataset_path: str, 
                      output_path: str,
                      model: str='sonar',
                      buffer_size: int=32,
                      testing: bool=False
                      ):
        """Infer labels for a dataset using the Sonar API.

        Args:
            dataset_path (str): Path to the input dataset (CSV file).
            output_path (str): Path to the output file (CSV) to save predictions.
            model (str, optional): Model to use for inference. Defaults to 'sonar'.
            buffer_size (int, optional): Number of rows to process and save in memory before writing to disk. Defaults to 32.
            testing (bool, optional): Whether to run in testing mode, only inferring the top 3 rows. Defaults to False.

        Raises:
            FileExistsError: If the output file already exists.
            ValueError: If the dataset is invalid.
        """
        dataset = pd.read_csv(dataset_path)
        if testing:
            dataset = dataset.head(3)
            
        output_columns = dataset.columns.tolist() + ["predicted_label", "confidence", "reasoning"]
        
        if os.path.exists(output_path):
            raise FileExistsError(f"Output file {output_path} already exists. Please choose a different path or delete the existing file.")
        elif "Name" not in dataset.columns:
            raise ValueError("Dataset must contain a 'Name' column for processing.")
        
        # Initialize the output file with headers
        pd.DataFrame(columns=output_columns).to_csv(output_path, index=False)
        
        buffer = []
    
        for row in tqdm(dataset.itertuples(index=False), total=len(dataset), desc="Processing dataset"):
            name_prompt = generate_sonar_prompt(org_name=row.Name,
                                                province="Ontario")
            result = self._call_api(input_prompt=name_prompt, 
                                  model=model)
            
            new_row = list(row)+list(result.values())
                  
            buffer.append(new_row)
            
            if len(buffer) >= buffer_size:
                pd.DataFrame(buffer, columns=output_columns).to_csv(output_path, mode='a', header=False, index=False)
                buffer = []
        
        if buffer:
            pd.DataFrame(buffer, columns=output_columns).to_csv(output_path, mode='a', header=False, index=False)
            
    def _call_api(self, input_prompt: Prompt, model: str='sonar')->dict:
        """Make a single prediction using the Sonar API.

        Args:
            input_prompt (Prompt): The prompt to send to the API.
            model (str, optional): The model to use for prediction. Defaults to 'sonar'.

        Returns:
            dict: The API response containing the prediction results.
        Example:
            {
                "predicted_label": 1,
                "confidence": 0.95,
                "reasoning": "The organization provides services specifically for immigrant communities."
            }
        """
        payload = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": input_prompt.system
                },
                {
                    "role": "user",
                    "content": input_prompt.user
                }
            ],
            "response_format": {
                "type": "json_schema",
                "json_schema": {
                    "schema": SonarOutput.model_json_schema()
                }
            }
        }

        response = requests.post(self.url, headers=self.headers, json=payload)
        if not response.ok:
            print("Request Failed!")
            print("Status code:", response.status_code)
            print("Response text:", response.text)
            return dict(predicted_label="", confidence=0.0, reasoning=f"Request failed with status code {response.status_code}: {response.text}")
        else:
            data = response.json()
            sonar_results = SonarOutput.model_validate_json(data["choices"][0]["message"]["content"])
            sonar_results_json = json.loads(sonar_results.model_dump_json())
            return sonar_results_json
    