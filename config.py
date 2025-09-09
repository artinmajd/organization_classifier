"""
Configuration settings for the Organization Classification project.
This module centralizes all configuration to avoid hardcoded paths and settings.
"""

import os
from pathlib import Path
from typing import Optional

# Project root directory
PROJECT_ROOT = Path(__file__).parent.absolute()

# Data directories
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_DIR = PROJECT_ROOT / "output"
DB_DIR = PROJECT_ROOT / "db"

# Create directories if they don't exist
DATA_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)
DB_DIR.mkdir(exist_ok=True)

# Default file paths (can be overridden by environment variables)
DEFAULT_INPUT_FILE = os.getenv("INPUT_FILE", "sample_data.csv")
DEFAULT_OUTPUT_FILE = os.getenv("OUTPUT_FILE", "output/predictions.csv")
DEFAULT_NAME_COLUMN = os.getenv("NAME_COLUMN", "Name")

# Classification settings
DEFAULT_APPROACH = os.getenv("APPROACH", "name")
DEFAULT_COUNTRY = os.getenv("COUNTRY", "Canada")
DEFAULT_METHOD = os.getenv("METHOD", "crew")

# Feature flags
INFER_SERVICE_FLAG = os.getenv("INFER_SERVICE", "true").lower() == "true"
INFER_ETHNICITY_FLAG = os.getenv("INFER_ETHNICITY", "true").lower() == "true"

# Batch processing
BATCH_SIZE = int(os.getenv("BATCH_SIZE", "1"))

# API Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
SERPER_API_KEY = os.getenv("SERPER_API_KEY")
PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")

# Model settings
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "gpt-4o")
DEFAULT_TEMPERATURE = float(os.getenv("DEFAULT_TEMPERATURE", "0.0"))

# Validation
def validate_config():
    """Validate that required configuration is present."""
    required_api_keys = []
    
    if not OPENAI_API_KEY:
        required_api_keys.append("OPENAI_API_KEY")
    
    # SERPER_API_KEY is only required for web search functionality
    # PERPLEXITY_API_KEY is only required for Perplexity-based classification
    
    if required_api_keys:
        raise ValueError(f"Missing required environment variables: {', '.join(required_api_keys)}")
    
    return True

def get_input_file_path(file_path: Optional[str] = None) -> Path:
    """Get the full path to the input file."""
    if file_path is None:
        file_path = DEFAULT_INPUT_FILE
    
    # If it's already an absolute path, return it
    if os.path.isabs(file_path):
        return Path(file_path)
    
    # Otherwise, make it relative to project root
    return PROJECT_ROOT / file_path

def get_output_file_path(file_path: Optional[str] = None) -> Path:
    """Get the full path to the output file."""
    if file_path is None:
        file_path = DEFAULT_OUTPUT_FILE
    
    # If it's already an absolute path, return it
    if os.path.isabs(file_path):
        return Path(file_path)
    
    # Otherwise, make it relative to project root
    return PROJECT_ROOT / file_path

def ensure_output_directory(output_path: Path) -> None:
    """Ensure the output directory exists."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
