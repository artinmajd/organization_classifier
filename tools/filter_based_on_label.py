import pandas as pd
import argparse
from pathlib import Path

def filter_by_label(input_file: str, output_file: str, label_column: str = "Label", target_label: str = "yes"):
    """
    Filter CSV file based on label column.
    
    Args:
        input_file (str): Path to input CSV file
        output_file (str): Path to output CSV file
        label_column (str): Name of the label column
        target_label (str): Target label value to filter by
    """
    # Load the CSV file
    df = pd.read_csv(input_file)
    
    # Filter rows where label matches target (case-insensitive)
    filtered_df = df[df[label_column].astype(str).str.strip().str.lower() == target_label.lower()]
    
    # Ensure output directory exists
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    # Save the filtered data to a new file
    filtered_df.to_csv(output_file, index=False)
    
    print(f"Filtered {len(filtered_df)} rows (out of {len(df)}) where '{label_column}' = '{target_label}'")
    print(f"Filtered rows saved to: {output_file}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Filter CSV file based on label column")
    parser.add_argument("--input", "-i", required=True, help="Input CSV file path")
    parser.add_argument("--output", "-o", required=True, help="Output CSV file path")
    parser.add_argument("--label-column", default="Label", help="Name of the label column")
    parser.add_argument("--target-label", default="yes", help="Target label value to filter by")
    
    args = parser.parse_args()
    
    try:
        filter_by_label(args.input, args.output, args.label_column, args.target_label)
    except Exception as e:
        print(f"Error: {e}")
        exit(1)
