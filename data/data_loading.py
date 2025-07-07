import pandas as pd


def extract_name(text):
    """
    Extracts the first line from the given text.

    Args:
        text (str): The input text from which the first line needs to be extracted.

    Returns:
        str: The first line of the text.
    """
    if isinstance(text, str):  # Check if the input is a string
        return text.split('\n')[0]  # Split by newline and return the first part
    return None  # Return None if the input is not a string


df = pd.read_excel("IRCC-CRA.xlsx",sheet_name='Sample_data')

df["Name"] = df["Name"].apply(extract_name)


pd.set_option('display.max_columns', None)  # Show all columns
pd.set_option('display.max_colwidth', None)  # Show full cell content

df.to_csv("samples.csv", index=False)

print(df.head())