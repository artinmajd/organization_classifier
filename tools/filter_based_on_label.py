import pandas as pd

# Load the CSV file
input_file = "/Users/artinmajd/PycharmProjects/org_classification_crewai/data/Canada_latest/02_50-50_Split_Annotated Organizations 0513.csv"  # Change this to your actual file path
df = pd.read_csv(input_file)

# Filter rows where 'Label' is 'yes' (case-insensitive)
filtered_df = df[df['Label'].astype(str).str.strip().str.lower() == 'yes']

# Save the filtered data to a new file
output_file = "/Users/artinmajd/PycharmProjects/org_classification_crewai/data/Canada_latest/02_50-50_Split_Annotated Organizations 0513_YES.csv"
filtered_df.to_csv(output_file, index=False)

print(f"Filtered rows saved to: {output_file}")
