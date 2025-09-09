#!/usr/bin/env python3
"""
Setup script for the Organization Classification project.
This script helps users get started quickly by setting up the environment.
"""

import os
import shutil
from pathlib import Path

def setup_project():
    """Set up the project for first-time users."""
    print("🚀 Setting up Organization Classification project...")
    
    # Check if .env file exists
    env_file = Path(".env")
    env_template = Path("env.template")
    
    if not env_file.exists():
        if env_template.exists():
            print("📝 Creating .env file from template...")
            shutil.copy(env_template, env_file)
            print("✅ Created .env file. Please edit it with your API keys.")
        else:
            print("⚠️  env.template not found. Creating basic .env file...")
            with open(env_file, "w") as f:
                f.write("""# API Keys - Get these from the respective service providers
OPENAI_API_KEY=your_openai_api_key_here
SERPER_API_KEY=your_serper_api_key_here
PERPLEXITY_API_KEY=your_perplexity_api_key_here
DEEPSEEK_API_KEY=your_deepseek_api_key_here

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
""")
            print("✅ Created .env file. Please edit it with your API keys.")
    else:
        print("✅ .env file already exists.")
    
    # Create necessary directories
    directories = ["data", "output", "db"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created {directory}/ directory")
    
    # Check if sample data exists
    sample_data = Path("sample_data.csv")
    if not sample_data.exists():
        print("📊 Creating sample data file...")
        with open(sample_data, "w") as f:
            f.write("""Name,City,URL,Label
"Canadian Immigrant Settlement Association","Toronto","https://example.com","YES"
"Local Business Inc","Vancouver","https://example2.com","NO"
"Ethnic Community Center","Montreal","https://example3.com","YES"
""")
        print("✅ Created sample data file.")
    else:
        print("✅ Sample data file already exists.")
    
    print("\n🎉 Setup complete!")
    print("\nNext steps:")
    print("1. Edit the .env file with your API keys")
    print("2. Run: python main.py --validate-only")
    print("3. Run: python main.py --test-mode")
    print("4. Check the README.md for detailed usage instructions")

if __name__ == "__main__":
    setup_project()
