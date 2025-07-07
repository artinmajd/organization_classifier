import pandas as pd

# === Step 1: Load your CSV ===
input_path = '/Users/artinmajd/PycharmProjects/org_classification_crewai/data/Canada_latest/02_50-50_Split_Annotated Organizations 0513.csv'  # Replace this with your input file path
df = pd.read_csv(input_path)

# === Step 2: Drop rows where "Label" is blank (NaN or empty) ===
df = df[df["Label"].notna() & (df["Label"].astype(str).str.strip() != "")]

# === Step 3: Keep only rows that have a URL in either Armita's or Tharu's column ===
df = df[
    df["Website URL-Armita"].notna() & (df["Website URL-Armita"].astype(str).str.strip() != "") |
    df["Website URL-Tharu"].notna() & (df["Website URL-Tharu"].astype(str).str.strip() != "")
]

# === Step 4: Create a new column "URL" with the first available URL from Armita or Tharu ===
df["URL"] = df["Website URL-Armita"].combine_first(df["Website URL-Tharu"])

# === Step 5: Save the result ===
output_path = '/Users/artinmajd/PycharmProjects/org_classification_crewai/data/Canada_latest/02_50-50_Split_Annotated Organizations 0513_URL_alone.csv'  # Change this to your desired output file path
df.to_csv(output_path, index=False)

print(f"Filtered dataset with merged URLs saved to: {output_path}")
