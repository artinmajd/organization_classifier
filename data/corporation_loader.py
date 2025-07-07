import xml.etree.ElementTree as ET
import pandas as pd
import os

# Directory paths
input_dir = "/Users/artinmajd/Desktop/Organization_classification/OPEN_DATA_SPLIT/"
output_dir = "/Users/artinmajd/PycharmProjects/org_classification_crewai/data/Corporation_filtered"

# Ensure the output directory exists
os.makedirs(output_dir, exist_ok=True)

# Iterate through files from OPEN_DATA_1.xml to OPEN_DATA_94.xml
for i in range(1, 95):
    xml_file = os.path.join(input_dir, f"OPEN_DATA_{i}.xml")

    # Parse the XML file
    try:
        tree = ET.parse(xml_file)
        root = tree.getroot()
    except Exception as e:
        print(f"Error processing file {xml_file}: {e}")
        continue

    # Extracting all corporations
    data = []
    for corp in root.findall(".//corporation"):
        corp_id = corp.get("corporationId", "N/A")  # Extract Corporation ID

        # Extract Corporation Name
        name_element = corp.find(".//names/name[@current='true']")
        corp_name = name_element.text if name_element is not None else "N/A"

        # Extract Status Code
        status_element = corp.find(".//statuses/status[@current='true']")
        corp_status = status_element.get("code") if status_element is not None else "N/A"

        # Extract Act Code (Governing Legislation)
        act_element = corp.find(".//acts/act[@current='true']")
        corp_act = act_element.get("code") if act_element is not None else "N/A"

        # Filter based on Act Code
        if corp_act not in ["3", "14"]:
            continue

        # Extract Business Number
        business_number_element = corp.find(".//businessNumbers/businessNumber")
        business_number = business_number_element.text if business_number_element is not None else "N/A"

        # Extract Address Details
        address_element = corp.find(".//addresses/address[@current='true']")
        address_line = address_element.find("addressLine").text if address_element is not None and address_element.find(
            "addressLine") is not None else "N/A"
        city = address_element.find("city").text if address_element is not None and address_element.find(
            "city") is not None else "N/A"
        province = address_element.find("province").get("code") if address_element is not None and address_element.find(
            "province") is not None else "N/A"
        postal_code = address_element.find("postalCode").text if address_element is not None and address_element.find(
            "postalCode") is not None else "N/A"

        # Append extracted data
        data.append({
            "Corporation ID": corp_id,
            "Name": corp_name,
            "Status Code": corp_status,
            "Act Code (Governing Legislation)": corp_act,
            "Business Number": business_number,
            "Address Line": address_line,
            "City": city,
            "Province": province,
            "Postal Code": postal_code
        })

    # Convert extracted data to a DataFrame
    df = pd.DataFrame(data)

    # Save the filtered data to a CSV file
    output_file = os.path.join(output_dir, f"OPEN_DATA_{i}.csv")
    df.to_csv(output_file, index=False)
    print(f"Processed {xml_file} and saved {len(df)} rows to {output_file}")
