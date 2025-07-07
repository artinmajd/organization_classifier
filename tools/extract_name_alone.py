import pandas as pd

# === Step 1: Load your CSV ===
input_path = '/Users/artinmajd/PycharmProjects/org_classification_crewai/data/Canada_0409/Canada_0409.csv'  # Change this to the path of your CSV file
df = pd.read_csv(input_path)

# === Step 2: Drop rows where "Label" is blank (NaN or empty) ===
df = df[df["Label"].notna() & (df["Label"].astype(str).str.strip() != "")]

# === Step 3: Keep rows where "Approach-Armita" OR "Approach-Tharu" == "Name alone" ===
df = df[
    (df["Approach-Armita"] == "Name alone") |
    (df["Approach-Tharu"] == "Name alone")
]

# === Step 4: Save the result ===
output_path = 'canada_0409_name_alone.csv'  # Change this to your desired output file path
df.to_csv(output_path, index=False)

print(f"Filtered data saved to: {output_path}")
