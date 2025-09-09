import os
import pandas as pd
import argparse
from pathlib import Path

def merge_csv_files(input_dir: str, output_file: str):
    """
    Merge all CSV files in a directory into a single CSV file.
    
    Args:
        input_dir (str): Directory containing CSV files to merge
        output_file (str): Output file path for merged CSV
    """

    # List to store individual DataFrames
    dataframes = []
    
    # Check if input directory exists
    if not os.path.exists(input_dir):
        raise FileNotFoundError(f"Input directory not found: {input_dir}")
    
    # Iterate through all files in the directory
    for file_name in os.listdir(input_dir):
        # Check if the file is a CSV
        if file_name.endswith(".csv"):
            file_path = os.path.join(input_dir, file_name)
            try:
                # Read the CSV file into a DataFrame
                df = pd.read_csv(file_path)
                dataframes.append(df)
                print(f"Added {file_name} with {len(df)} rows.")
            except Exception as e:
                print(f"Error reading {file_name}: {e}")
    
    if not dataframes:
        print("No CSV files found in the input directory.")
        return
    
    # Merge all DataFrames into a single DataFrame
    merged_df = pd.concat(dataframes, ignore_index=True)
    
    # Ensure output directory exists
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Save the merged DataFrame to a CSV file
    merged_df.to_csv(output_file, index=False)
    print(f"Merged {len(dataframes)} files into {output_file} with {len(merged_df)} rows.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Merge CSV files from a directory")
    parser.add_argument("--input-dir", "-i", required=True, help="Directory containing CSV files to merge")
    parser.add_argument("--output", "-o", required=True, help="Output CSV file path")
    
    args = parser.parse_args()
    
    try:
        merge_csv_files(args.input_dir, args.output)
    except Exception as e:
        print(f"Error: {e}")
        exit(1)
