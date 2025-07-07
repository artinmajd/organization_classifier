import pandas as pd
from tqdm import tqdm
from dotenv import load_dotenv

# Import the name-based agent factory from the modularized agents directory
from name_based import predict_name_based

# Import external web classification tools for non-agent-based processing
from web_based import lookup_sonar, lookup_url_sonar, infer

# Load environment variables from the .env file (e.g., API keys)
load_dotenv()


# class ScenarioCrew:
#     """
#     Orchestrates a CrewAI-based classification flow using name-based agents and tasks.
#     For URL or Web-based methods, classification is handled outside CrewAI.
#     """
#
#     def __init__(self, org_name=None, org_url=None, web_search=False):
#         # Determine which classification method to use based on inputs
#         if org_name and not org_url and not web_search:
#             self.task_type = "name"
#             self.org_name = org_name
#         elif org_url and not org_name:
#             self.task_type = "url"
#             self.org_url = org_url
#         elif org_name and org_url:
#             self.task_type = "name-and-url"
#             self.org_name = org_name
#             self.org_url = org_url
#         elif org_name and web_search:
#             self.task_type = "name-and-Web-search"
#             self.org_name = org_name
#         else:
#             raise ValueError("Invalid input combination. Please provide a valid input.")
#
#         self.tasks = ProjectTasks()
#
#         # Only the name-based flow uses a CrewAI agent and task
#         if self.task_type == "name":
#             self.org_identifier = get_name_based_agent()
#             self.org_type_identification = self.tasks.org_type_identification_by_name(
#                 self.org_identifier, self.org_name)
#         else:
#             self.org_identifier = None
#             self.org_type_identification = None
#
#     def run(self):
#         """
#         Executes the CrewAI-based classification (only for name-based).
#         """
#         crew = Crew(agents=[self.org_identifier], tasks=[self.org_type_identification], verbose=False)
#         crew.kickoff()
#         return self.org_type_identification.output.raw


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
        return infer(data, org_information,country)
    else:
        raise ValueError("Invalid task_type.")


if __name__ == "__main__":
    # Load the dataset
    df = pd.read_csv("/Users/artinmajd/PycharmProjects/org_classification_crewai/data/Canada_0409/canada_0409_URL_alone.csv")
    df = df.loc[0:1, :].reset_index(drop=True)  # Optional: Limit the number of rows for testing
    name_column = "Name"
    approach = "url"        # Specify which classification approach to use :"name","name-direct","url", "name-and-Web-search" etc.
    host_country = "Canada"
    output_file = "/Users/artinmajd/PycharmProjects/org_classification_crewai/output/NY/Name/Name_NY_Validation_direct_temp.csv"
    batch_size = 1
    buffer = []

    # Add output columns to the DataFrame
    additional_columns = ["organization info", "output", "prediction label", "certainty", "model reasoning"]
    for col in additional_columns:
        df[col] = ""

    # Write the output header to the CSV
    df.head(0).to_csv(output_file, mode="w", index=False)

    # Iterate through each row of the DataFrame for classification
    for idx, row in tqdm(df.iterrows(), total=len(df), desc="Processing rows"):
        org_info = ""  # Placeholder for web info (used in web-based modes)

        # Choose prediction logic based on approach
        if approach == "name":
            output = generate_prediction(row[name_column], task_type="name", country=host_country, method="crew")
        elif approach == "name-direct":
            output = generate_prediction(row[name_column], task_type="name", country=host_country, method="direct")
        elif approach == "url":
            org_info = lookup_url_sonar(row["URL"])
            output = infer(row[name_column], org_info, host_country)
        elif approach == "name-and-Web-search":
            org_info = lookup_sonar(row[name_column], row.get("City") if row.get("City") else None)
            output = infer(row[name_column], org_info, host_country)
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
