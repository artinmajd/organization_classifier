# Organization Classification with AI Agents

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An AI-powered system that identifies whether organizations are immigrant-oriented based on their name, website, or online presence. This project leverages multiple LLM-powered classification approaches, including CrewAI agents, to make informed predictions about organizational focus and services.

## 🎯 Project Overview

The system supports multiple classification approaches:

- **Name-based classification** — Uses key terms, diaspora indicators, and cultural cues
- **URL-based classification** — Analyzes the content of the organization's website  
- **Name + Web Search** — Enriches name-based analysis with real-time internet data

Each classification returns a structured response:
- **Prediction**: YES or NO
- **Certainty score**: 50–100
- **Explanation**: Detailed reasoning for the classification

## 🚀 Features

- **Multiple Classification Methods**: Choose between name-only, URL-based, or web-enhanced analysis
- **CrewAI Integration**: Advanced agent-based reasoning for complex classification tasks
- **Configurable Pipeline**: Flexible configuration through environment variables and command-line arguments
- **Batch Processing**: Efficient processing of large datasets
- **Service Inference**: Additional analysis of immigrant-specific services
- **Ethnicity Representation**: Identification of community representation patterns
- **Docker Support**: Containerized deployment for consistent environments

## 📋 Requirements

- Python 3.10 or higher
- Poetry (recommended) or pip
- API keys for:
  - OpenAI (required)
  - Serper (optional, for web search)
  - Perplexity (optional, for enhanced web analysis)

## 🛠️ Installation

### Option 1: Using Poetry (Recommended)

1. **Clone the repository**
   ```bash
   git clone https://github.com/artinmajd/org_classification_crewai.git
   cd org_classification_crewai
   ```

2. **Install Poetry** (if not already installed)
   ```bash
   curl -sSL https://install.python-poetry.org | python3 -
   ```

3. **Install dependencies**
   ```bash
   poetry install
   ```

4. **Activate the virtual environment**
   ```bash
   poetry shell
   ```

### Option 2: Using pip

1. **Clone the repository**
   ```bash
   git clone https://github.com/artinmajd/org_classification_crewai.git
   cd org_classification_crewai
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the root directory (copy from `env.template`):

```bash
cp env.template .env
```

Edit the `.env` file with your API keys:

```env
# Required API Keys
OPENAI_API_KEY=your_openai_api_key_here

# Optional API Keys (for enhanced features)
SERPER_API_KEY=your_serper_api_key_here
PERPLEXITY_API_KEY=your_perplexity_api_key_here

# File Paths (optional - defaults will be used if not specified)
INPUT_FILE=data/sample_organizations.csv
OUTPUT_FILE=output/predictions.csv
NAME_COLUMN=Name

# Classification Settings
APPROACH=name
COUNTRY=Canada
METHOD=crew

# Feature Flags
INFER_SERVICE=true
INFER_ETHNICITY=true

# Processing Settings
BATCH_SIZE=1
DEFAULT_MODEL=gpt-4o
DEFAULT_TEMPERATURE=0.0
```

⚠️ **Important**: Never commit your `.env` file to version control. It's already included in `.gitignore`.

### Getting Started with Sample Data

The repository includes `sample_data.csv` with three example organizations:
- **Canadian Immigrant Settlement Association** (Toronto) - Immigrant-oriented
- **Local Business Inc** (Vancouver) - Not immigrant-oriented  
- **Ethnic Community Center** (Montreal) - Immigrant-oriented

This sample data is perfect for:
- Testing the system without your own data
- Understanding the expected input format
- Validating your API configuration
- Learning how different approaches work

### Input Data Format

Your input CSV file should contain at least a `Name` column. Additional optional columns:

- `City`: Helps improve web search accuracy
- `URL`: Required for URL-based classification
- `Label`: Ground truth labels (for evaluation)

**Sample Data Included**: The repository includes `sample_data.csv` with example organizations to help you get started:

```csv
Name,City,URL,Label
"Canadian Immigrant Settlement Association","Toronto","https://example.com","YES"
"Local Business Inc","Vancouver","https://example2.com","NO"
"Ethnic Community Center","Montreal","https://example3.com","YES"
```

This sample data is automatically used as the default input, so you can test the system immediately!

## 🏃‍♂️ Usage

### Quick Start (Recommended for First-Time Users)

```bash
# 1. First, validate your configuration
python main.py --validate-only

# 2. Test with sample data (processes only first row)
python main.py --test-mode

# 3. Run full classification on sample data
python main.py

# 4. Check the results
cat output/predictions.csv
```

### Basic Usage

```bash
# Run with default settings (uses sample data)
python main.py

# Run with custom input and output files
python main.py --input data/my_organizations.csv --output results/predictions.csv

# Run in test mode (processes only first row)
python main.py --test-mode

# Validate configuration only
python main.py --validate-only
```

### Advanced Usage

```bash
# Use web search approach with service inference
python main.py \
  --approach name-and-Web-search \
  --infer-service \
  --infer-ethnicity \
  --country Canada

# Use direct LLM method instead of CrewAI
python main.py \
  --approach name \
  --method direct \
  --batch-size 5

# Custom column names
python main.py \
  --name-column "Organization Name" \
  --input data/custom_format.csv
```

### Command Line Options

| Option | Short | Description | Default |
|--------|-------|-------------|---------|
| `--input` | `-i` | Input CSV file path | `sample_data.csv` |
| `--output` | `-o` | Output CSV file path | `output/predictions.csv` |
| `--approach` | `-a` | Classification approach | `name` |
| `--country` | `-c` | Host country | `Canada` |
| `--method` | `-m` | Method for name-based classification | `crew` |
| `--name-column` | | Name of the organization column | `Name` |
| `--infer-service` | | Enable service inference | `true` |
| `--infer-ethnicity` | | Enable ethnicity representation inference | `true` |
| `--batch-size` | | Batch size for processing | `1` |
| `--test-mode` | | Run in test mode (first row only) | `false` |
| `--validate-only` | | Only validate configuration | `false` |

### Classification Approaches

1. **`name`**: Uses only the organization name with CrewAI agents
2. **`name-direct`**: Uses only the organization name with direct LLM calls
3. **`url`**: Analyzes the organization's website content
4. **`name-and-Web-search`**: Combines name analysis with web search results

## 🐳 Docker Usage

```bash
# Build the Docker image
docker build -t org-classification .

# Run with environment variables
docker run -e OPENAI_API_KEY=your_key \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/output:/app/output \
  org-classification

# Run with custom configuration
docker run -e OPENAI_API_KEY=your_key \
  -e INPUT_FILE=data/my_data.csv \
  -e OUTPUT_FILE=output/results.csv \
  -v $(pwd)/data:/app/data \
  -v $(pwd)/output:/app/output \
  org-classification
```

## 🛠️ Development

### Project Structure

```
org_classification_crewai/
├── agents/                 # CrewAI agents for classification
├── name_based/            # Name-based classification modules
├── web_based/             # Web-based classification modules
├── tools/                 # Utility scripts for data processing
├── data/                  # Input data directory (gitignored)
├── output/                # Output results directory (gitignored)
├── sample_data.csv        # Sample data for testing (included in repo)
├── config.py              # Configuration management
├── main.py                # Main entry point
├── setup.py               # Setup script for first-time users
├── env.template           # Environment variables template
├── requirements.txt       # Python dependencies
├── pyproject.toml         # Poetry configuration
└── README.md              # This file
```

### Adding New Classification Methods

1. Create a new module in the appropriate directory (`name_based/` or `web_based/`)
2. Implement the classification logic
3. Add the new approach to the `generate_prediction` function in `main.py`
4. Update the argument parser choices

### Running Tests

```bash
# Validate configuration
python main.py --validate-only

# Test with sample data
python main.py --test-mode

# Test different approaches
python main.py --approach name --test-mode
python main.py --approach name-and-Web-search --test-mode
```

## 📊 Output Format

The system generates CSV files with the following columns:

- **Original columns**: All columns from the input file
- **organization info**: Web search results (for web-based approaches)
- **output**: Raw model output
- **prediction label**: Binary prediction (0 or 1)
- **certainty**: Confidence score (0-100)
- **model reasoning**: Explanation for the prediction
- **immigrant service tags**: Identified services (if enabled)
- **ethnicity representation**: Community representation (if enabled)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [CrewAI](https://github.com/joaomdmoura/crewAI) for the agent framework
- [OpenAI](https://openai.com/) for the language models
- [Perplexity AI](https://www.perplexity.ai/) for web search capabilities

---

**Note**: This project is designed for research and educational purposes. Please ensure you comply with the terms of service of all API providers and respect data privacy regulations when processing organizational data.
