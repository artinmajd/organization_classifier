# Organization Classification with AI Agents
This project identifies whether an organization is immigrant-oriented based on its name, website, or online presence. It leverages LLM-powered classification logic, including a component powered by CrewAI agents, to make informed predictions.

# Project Overview
The system supports multiple classification approaches:

Name-based classification — using key terms, diaspora indicators, and cultural cues

URL-based classification — analyzing the content of the organization's website

Name + Web Search — enriching name-based analysis with real-time internet data

Each classification returns a structured response:
YES or NO, certainty score (50–100), and a short explanation.

# Setup & Installation
1. Clone the Repository
git clone https://github.com/artinmajd/organization_classification.git
cd organization_classification

2. Use Poetry to Install Dependencies
Ensure you have Poetry installed: https://python-poetry.org/docs/#installation

Then run:
poetry install

3. (Optional) Activate the Virtual Environment
poetry shell

4. Alternative: Using pip (only if you can't use Poetry)
pip install -r requirements.txt

# Environment Variables
Create a .env file in the root directory with your API keys:

OPENAI_API_KEY=your-key
SERPER_API_KEY=your-key

⚠️ Do not commit this file to GitHub.

# Running the Classifier
Edit main.py to:

Choose your classification method (name, url, or name-and-Web-search)

Set the input dataset path and output file

Set the name column of your input file

Set the host country

Run the script:

python main.py

The classified results will be saved in the output CSV you specified.

# Project Structure
.
├── agents.py - Defines CrewAI agents used in some modes
├── main.py - Main entry point for running classifications
├── tasks.py - Task prompts and criteria
├── web_gpt.py - Web search and web-based classification logic
├── search_tools.py - Tool wrapper for internet scraping
├── requirements.txt - Dependencies (for pip-based installs)
├── pyproject.toml - Poetry project configuration
├── .env - (Ignored) API keys
├── output/ - Generated results (ignored)
├── data/ - Input CSV files (ignored)
└── .gitignore - Keeps sensitive and generated files out of Git

# Notes
Use Poetry for consistent dependency management and reproducibility

.env, data/, and output/ folders are ignored via .gitignore
