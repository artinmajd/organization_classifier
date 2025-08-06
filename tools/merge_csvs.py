import os
import pandas as pd

# Directory containing the output CSV files
input_dir = "/Users/artinmajd/PycharmProjects/org_classification_crewai/output/Canada/WEB/Sonar + gpt/canada_services"
output_file = ("/Users/artinmajd/PycharmProjects/org_classification_crewai/output/Canada/WEB/Sonar + gpt/canada_services/Canada_YES_services.csv")

# List to store individual DataFrames
dataframes = []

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

# Merge all DataFrames into a single DataFrame
merged_df = pd.concat(dataframes, ignore_index=True)

# Save the merged DataFrame to a CSV file
merged_df.to_csv(output_file, index=False)
print(f"Merged {len(dataframes)} files into {output_file} with {len(merged_df)} rows.")
