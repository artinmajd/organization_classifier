import pandas as pd
from tqdm import tqdm
from dotenv import load_dotenv
import os
import argparse
from pathlib import Path

# Import the name-based agent factory from the modularized agents directory
from name_based import predict_name_based

# Import external web classification tools for non-agent-based processing
from web_based import lookup_sonar, lookup_url_sonar, infer_immigrant_oriented, infer_service, infer_ethnicity_representation

# Import configuration
from config import (
    validate_config, get_input_file_path, get_output_file_path, 
    ensure_output_directory, DEFAULT_APPROACH, DEFAULT_COUNTRY, 
    DEFAULT_METHOD, INFER_SERVICE_FLAG, INFER_ETHNICITY_FLAG, BATCH_SIZE
)

# Load environment variables from the .env file (e.g., API keys)
load_dotenv()


def generate_prediction(data, task_type, country="Canada", method="crew"):
    """
    Unified prediction entrypoint for different approaches.
    - For name-based classification: uses either CrewAI or direct LLM based on `method`.
    - For web-based tasks: uses Perplexity + GPT-based reasoning.
    """
    if task_type == "name":
        return predict_name_based(data, country, method=method)
    elif task_type == "name-and-Web-search":
        org_information = lookup_sonar(data)
        return infer_immigrant_oriented(data, org_information, country)
    else:
        raise ValueError("Invalid task_type.")


####################### PLEASE READ BEFORE RUNNING ############################
# In order to prevent any unwanted pricing issues or overwriting of valuable results,
# please read the notes below and make sure you understand how this pipeline works.
#
# ------------------------------------------------------------------------------
# INPUT FORMAT:
# - The input CSV must include at least a "Name" column (required).
# - Optionally, a "City" column is recommended to help improve web search accuracy.
# - If URL-based classification is used, a "URL" column is also required.
# - You may already have columns like "output", "organization info", etc. in your file.
#   These will be overwritten row-by-row during execution regardless of their initial content.
#
# ------------------------------------------------------------------------------
# GENERAL BEHAVIOR:
# - The script will process each organization starting from the row specified by:
#       df = df.loc[START_ROW:, :]
# - For each organization, a classification is made based on the selected approach:
#     - "name"                   → uses only the organization's name
#     - "url"                    → uses only the URL
#     - "name-direct"           → direct model call using the name
#     - "name-and-Web-search"   → uses name + web-retrieved information
#
# ------------------------------------------------------------------------------
# FLAGS AND THEIR EFFECT:
# - Currently the infer_service_flag and infer_ethnicity_representation_flag are only implemented for
# "name-and-Web-search" approach
# - infer_service_flag (True/False):
#     - If True, the script will run `infer_service()` and populate the column:
#         "immigrant service tags"
#     - This infers whether the org serves newcomers, refugees, or represents a community.
#
# - infer_ethnicity_representation_flag (True/False):
#     - If True and if "Community representation" is included in the service tags,
#       the script will run `infer_ethnicity_representation()` and populate:
#         "ethnicity representation"
#     - Otherwise, the value will be set to "none".
#
# ------------------------------------------------------------------------------
# OUTPUT:
# - The processed results will be saved incrementally to a CSV defined by `output_file`.
# - If a file with the same name already exists, the script will raise an error
#   and terminate to avoid accidental overwriting.
#
# ------------------------------------------------------------------------------
# BEST PRACTICES:
# - Always work on a copy of your dataset before running this script if you want your original file to be untouched.
# - Monitor usage if calling paid APIs (e.g., OpenAI, Sonar).
# - Use `infer_service_flag` and `infer_ethnicity_representation_flag` only when needed
#   to reduce unnecessary API calls and associated costs.
#
# ------------------------------------------------------------------------------




def main():
    """Main function to run the organization classification pipeline."""
    parser = argparse.ArgumentParser(description="Organization Classification with AI Agents")
    parser.add_argument("--input", "-i", help="Input CSV file path", default=None)
    parser.add_argument("--output", "-o", help="Output CSV file path", default=None)
    parser.add_argument("--approach", "-a", help="Classification approach", 
                       choices=["name", "name-direct", "url", "name-and-Web-search"], 
                       default=DEFAULT_APPROACH)
    parser.add_argument("--country", "-c", help="Host country", default=DEFAULT_COUNTRY)
    parser.add_argument("--method", "-m", help="Method for name-based classification", 
                       choices=["crew", "direct"], default=DEFAULT_METHOD)
    parser.add_argument("--name-column", help="Name of the column containing organization names", 
                       default="Name")
    parser.add_argument("--infer-service", action="store_true", 
                       help="Enable service inference", default=INFER_SERVICE_FLAG)
    parser.add_argument("--infer-ethnicity", action="store_true", 
                       help="Enable ethnicity representation inference", default=INFER_ETHNICITY_FLAG)
    parser.add_argument("--batch-size", type=int, help="Batch size for processing", 
                       default=BATCH_SIZE)
    parser.add_argument("--test-mode", action="store_true", 
                       help="Run in test mode (process only first row)")
    parser.add_argument("--validate-only", action="store_true", 
                       help="Only validate configuration and exit")
    
    args = parser.parse_args()
    
    # Validate configuration
    try:
        validate_config()
        print("✓ Configuration validated successfully")
    except ValueError as e:
        print(f"✗ Configuration error: {e}")
        print("Please check your .env file and ensure all required API keys are set.")
        return 1
    
    if args.validate_only:
        return 0
    
    # Get file paths
    input_file = get_input_file_path(args.input)
    output_file = get_output_file_path(args.output)
    
    # Ensure output directory exists
    ensure_output_directory(output_file)
    
    # Check if input file exists
    if not input_file.exists():
        print(f"✗ Input file not found: {input_file}")
        print("Please provide a valid input file path or place your data in the data/ directory.")
        return 1
    
    # Load the dataset
    try:
        df = pd.read_csv(input_file)
        print(f"✓ Loaded dataset with {len(df)} rows from {input_file}")
    except Exception as e:
        print(f"✗ Error loading dataset: {e}")
        return 1
    
    # Test mode: process only first row
    if args.test_mode:
        df = df.head(1)
        print("🧪 Running in test mode (processing only first row)")
    
    # Configuration
    name_column = args.name_column
    approach = args.approach
    host_country = args.country
    infer_service_flag = args.infer_service
    infer_ethnicity_representation_flag = args.infer_ethnicity
    batch_size = args.batch_size
    buffer = []
    
    print(f"📊 Configuration:")
    print(f"   Approach: {approach}")
    print(f"   Country: {host_country}")
    print(f"   Method: {args.method}")
    print(f"   Name column: {name_column}")
    print(f"   Infer service: {infer_service_flag}")
    print(f"   Infer ethnicity: {infer_ethnicity_representation_flag}")
    print(f"   Output file: {output_file}")
    print()

    # Add output columns to the DataFrame
    additional_columns = ["organization info", "output", "prediction label", "certainty", "model reasoning"]
    if infer_service_flag:
        additional_columns.append("immigrant service tags")
    if infer_ethnicity_representation_flag:
        additional_columns.append("ethnicity representation")
    for col in additional_columns:
        df[col] = ""

    # Write the output header to the CSV
    if os.path.exists(output_file):
        raise FileExistsError("Model outputs already exist, you will overwrite previous results.")
    else:
        df.head(0).to_csv(output_file, mode="w", index=False)

    # Iterate through each row of the DataFrame for classification
    for idx, row in tqdm(df.iterrows(), total=len(df), desc="Processing rows"):
        org_info = ""  # Placeholder for web info (used in web-based modes)
        service= ""

        # Choose prediction logic based on approach
        if approach == "name":
            output = generate_prediction(row[name_column], task_type="name", country=host_country, method="crew")
        elif approach == "name-direct":
            output = generate_prediction(row[name_column], task_type="name", country=host_country, method="direct")
        elif approach == "url":
            org_info = lookup_url_sonar(row["URL"])
            output = infer_immigrant_oriented(row[name_column], org_info, host_country)
        elif approach == "name-and-Web-search":
            org_info = lookup_sonar(row[name_column], row.get("City") if row.get("City") else None)
            output = infer_immigrant_oriented(row[name_column], org_info, host_country)
            if infer_service_flag:
                service = infer_service(row[name_column], org_info)
                df.at[idx, "immigrant service tags"] = service
            if infer_ethnicity_representation_flag:
                if service and "community representation" in service.lower():
                    ethnicity_representation = infer_ethnicity_representation(row[name_column], org_info)
                    df.at[idx, "ethnicity representation"] = ethnicity_representation
                else:
                    df.at[idx, "ethnicity representation"] = "none"
        else:
            raise ValueError("Invalid approach.")

        # Record raw output
        df.at[idx, "organization info"] = org_info
        df.at[idx, "output"] = output

        # Split output into label, certainty, and reasoning
        row_df = df.iloc[[idx]].copy()
        row_df[["prediction label", "certainty", "model reasoning"]] = row_df["output"].str.split(',', n=2, expand=True)
        row_df = row_df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)
        row_df["prediction label"] = row_df["prediction label"].map({'YES': 1, 'NO': 0})
        row_df["certainty"] = pd.to_numeric(row_df["certainty"], errors="coerce")

        buffer.append(row_df)

        # Write out in batches to avoid memory buildup
        if len(buffer) >= batch_size:
            pd.concat(buffer).to_csv(output_file, mode="a", header=False, index=False)
            buffer = []

    # Write any remaining results
    if buffer:
        pd.concat(buffer).to_csv(output_file, mode="a", header=False, index=False)
    
    print(f"✅ Classification complete! Results saved to: {output_file}")
    return 0


if __name__ == "__main__":
    exit(main())
