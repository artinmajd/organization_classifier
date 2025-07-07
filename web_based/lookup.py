import requests
from textwrap import dedent
from dotenv import load_dotenv
import os

load_dotenv()
PERPLEXITY_API_KEY = os.getenv("PERPLEXITY_API_KEY")


def lookup_sonar(org_name, city=None):
    prompt1 = dedent(f"""
            Please conduct a **comprehensive Web search** to gather the **best available information** about the organization {org_name} {city}.
    If **direct information is limited**, look for **related or indirect sources** that may provide insights into its 
    **mission, activities, or possible affiliations**. Please do the best you can and never say you could not find anything.

    ### **Output Structure**
    Ensure that the final output is a paragraph that answers to all of these question but not too long:

    1. Mission and Services:
       - Obtain the **organization’s mission statement** and details about the services it provides, particularly for **immigrant or diaspora communities**.
       - If unavailable, look for **similar organizations** with overlapping **names, locations, or missions**.
    2. Immigrant-specific services:
        -identify and explain the services that this organization provides specifically to immigrants (not everybody)
        -Say None if you couldn't find anything.
    3. Target Demographic:
       - Identify the **primary communities** the organization serves (e.g., ethnic, national, religious, or cultural groups).
       - If no direct information is found, determine if the organization name has **historical, linguistic, or cultural significance** that might hint at its focus.

    4. Nonprofit Status:
       - Determine if the organization is **registered as a nonprofit or charity** and provide relevant **legal or tax-exempt details**.
       - If official listings are unavailable, check for **mentions in grant databases, donation records, or nonprofit directories**.

    5. Community Engagement:
       - Explore the organization’s involvement in **community events**, collaborations with other **immigrant-focused groups**, or **cultural preservation projects**.
       - If no direct data is found, look for **press releases, news articles, or partnerships** with related organizations.

    6. Public Perception and Impact:
       - Collect **testimonials, reviews, or articles** that discuss its **reputation and impact** within immigrant communities.
       - If unavailable, find **similar organizations** with the same **name structure or objectives** and analyze their impact.

    7. Leadership and Staff:
       - Gather background information about the **organization’s leadership**, emphasizing their **connections to immigrant communities**.
       - If names of key figures are missing, check if **the organization shares board members or founders** with other **nonprofits, businesses, or initiatives**.

    8. Funding and Support:
       - Identify **major funding sources, grants, or sponsorships**, particularly from entities that support **immigrant services**.
       - If unavailable, look for **past tax filings, foundation support, or relevant financial disclosures**.

    9. Geographical Focus:
       - Determine the **regions or communities where the organization operates**, especially those with **significant immigrant populations**.
       - If no direct location is found, check for **mentions in government, academic, or community resource databases**.

    10. Online Presence:
       - Review content from its **official website, social media, and online directories** showcasing its programs, events, or resources.
       - If the organization **has no active website**, search for **historical Web pages (Wayback Machine), local business listings, or mentions on community forums**.
            """)
    prompt2 = dedent(f"""Please conduct a **comprehensive Web search** to gather the **best available information** 
    about the organization {org_name} {city}.
If **direct information is limited**, look for **related or indirect sources** that may provide insights into its 
**mission, activities, affiliations, or community involvement**. Please be thorough and **never say nothing was found**; look for partial, inferred, or adjacent information as needed.

### **Output Structure**
Provide a concise paragraph that answers the following questions. The output should be **clear and complete but not excessively long**.

1. **Mission and Services**:
   - Extract the organization’s **mission statement** and explain the nature of its services.
   - Focus especially on **immigrant, diaspora, cultural, or community services**.

2. **Immigrant-specific Services**:
   - Identify and describe services **targeted specifically to immigrants or diaspora groups** (not generic public services).
   - Mention services like **settlement, legal aid, language training, cultural integration**, etc.
   - Say **None** if no such services are found, but mention **community or cultural activities** if relevant.

3. **Target Demographic**:
   - Determine which **ethnic, religious, linguistic, or cultural communities** the organization appears to serve.
   - If no direct evidence, consider if the **organization’s name contains foreign words, ethnic references, or cultural significance** that imply a diaspora connection.

4. **Nonprofit or Charity Status**:
   - Check if the organization is a **registered nonprofit or charity**, or has a tax ID or nonprofit designation.
   - If unavailable, look for **donation pages, funders, government listings, or partner organizations**.

5. **Community Engagement**:
   - Mention any **cultural events, outreach efforts, educational programs, or community partnerships** the organization is involved in.
   - Look for **news coverage, public events, or collaborations with immigrant support groups**.

6. **Public Perception and Impact**:
   - Summarize any available **testimonials, community responses, or external articles** reflecting on the organization’s work.

7. **Leadership and Staff**:
   - Find and name **leaders, founders, or board members**, especially those connected to diaspora communities.

8. **Funding and Support**:
   - Look for **grants, donors, partnerships, or sponsorships** from organizations that support immigrants, diaspora causes, or cultural preservation.
   - Include any references to **financial support from local or federal immigrant-related programs**.

9. **Geographical Focus**:
   - State where the organization is **active or registered**, especially if located in or serving areas with **high immigrant populations**.
   - Mention if its name or presence aligns with **immigrant hubs or diaspora-rich cities**.

10. **Online Presence**:
    - Summarize what the organization shares via its **website, social media, or online directories** (e.g., services, programs, calendar).
    - If no official presence is found, check for **mentions in community portals, archived pages, or local event listings**.
""")

    # Set up the API request
    api_url = "https://api.perplexity.ai/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
    }
    data = {
        "model": "sonar",  # Specify the model
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt2}
        ],
        "stream": False,
        "temperature": 0.0,  # Minimum temperature for deterministic output
    }

    try:
        # Make the API call
        response = requests.post(api_url, headers=headers, json=data)
        response.raise_for_status()  # Raise an error for bad status codes

        # Extract and return the assistant's response
        output = response.json()

        # Extract citations
        citations = output.get('citations', [])

        return output['choices'][0]['message']['content']

    except Exception as e:
        return f"An error occurred: {e}"


def lookup_url_sonar(org_url):
    prompt = f"""explain comprehensively about the organization corresponding to this url:  {org_url}
    your response must contain answer to each of these sections with the same structure.

    output structure:
    1. **Mission and Services**:
       - Extract the organization’s **mission statement** and explain the nature of its services.
       - Focus especially on **immigrant, diaspora, cultural, or community services**.

    2. **Immigrant-specific Services**:
       - Identify and describe services **targeted specifically to immigrants or diaspora groups** (not generic public services).
       - Mention services like **settlement, legal aid, language training, cultural integration**, etc.
       - Say **None** if no such services are found, but mention **community or cultural activities** if relevant.

    3. **Target Demographic**:
       - Determine which **ethnic, religious, linguistic, or cultural communities** the organization appears to serve.
       - If no direct evidence, consider if the **organization’s name contains foreign words, ethnic references, or cultural significance** that imply a diaspora connection.

    4. **Nonprofit or Charity Status**:
       - Check if the organization is a **registered nonprofit or charity**, or has a tax ID or nonprofit designation.
       - If unavailable, look for **donation pages, funders, government listings, or partner organizations**.

    5. **Community Engagement**:
       - Mention any **cultural events, outreach efforts, educational programs, or community partnerships** the organization is involved in.
       - Look for **news coverage, public events, or collaborations with immigrant support groups**.

    6. **Public Perception and Impact**:
       - Summarize any available **testimonials, community responses, or external articles** reflecting on the organization’s work.

    7. **Leadership and Staff**:
       - Find and name **leaders, founders, or board members**, especially those connected to diaspora communities.

    8. **Funding and Support**:
       - Look for **grants, donors, partnerships, or sponsorships** from organizations that support immigrants, diaspora causes, or cultural preservation.
       - Include any references to **financial support from local or federal immigrant-related programs**.

    9. **Geographical Focus**:
       - State where the organization is **active or registered**, especially if located in or serving areas with **high immigrant populations**.
       - Mention if its name or presence aligns with **immigrant hubs or diaspora-rich cities**.

    notes:
    even if the website is not in english try to answer to these questions.
    if the website is not accessible the output must be "Website Inaccessible".
    """

    # Set up the API request
    api_url = "https://api.perplexity.ai/chat/completions"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
    }
    data = {
        "model": "sonar",  # Specify the model
        "messages": [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ],
        "stream": False,
        "temperature": 0.0,  # Minimum temperature for deterministic output
    }

    try:
        # Make the API call
        response = requests.post(api_url, headers=headers, json=data)
        response.raise_for_status()  # Raise an error for bad status codes

        # Extract and return the assistant's response
        output = response.json()

        # Extract citations
        citations = output.get('citations', [])

        return output['choices'][0]['message']['content']

    except Exception as e:
        return f"An error occurred: {e}"
