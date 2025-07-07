import pandas as pd
import os
import sys

def shuffle_excel(file_path):
    # Check if file is Excel
    if not file_path.endswith(('.xlsx', '.xls')):
        raise ValueError("Please provide a valid Excel file.")

    # Read Excel file
    df = pd.read_excel(file_path)

    # Shuffle the rows
    df_shuffled = df.sample(frac=1).reset_index(drop=True)

    # Generate output file path with _shuffled
    base_name = os.path.splitext(file_path)[0]
    output_path = f"{base_name}_shuffled.csv"

    # Save as CSV
    df_shuffled.to_csv(output_path, index=False)
    print(f"Shuffled file saved to: {output_path}")

# If run directly, take the file path from command-line
if __name__ == "__main__":
    shuffle_excel("/Users/artinmajd/PycharmProjects/org_classification_crewai/data/Selected organizations.xlsx")
