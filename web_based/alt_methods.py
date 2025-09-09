from textwrap import dedent
import os

from openai import OpenAI
from dotenv import load_dotenv
import requests

load_dotenv()
client = OpenAI()


def call_web_gpt(org_name):
    """
    Fetches information about an organization using OpenAI's Responses API with Web search.

    Args:
        org_name (str): The name of the organization.

    Returns:
        str: Information retrieved about the organization.
    """
    print(f'searching the Web for {org_name} ...')
    try:
        # Define the prompt
        prompt = dedent(f"""
        
        Output Format:
        Return the classification in one line, comma-separated, using this format:
        
        YES (or NO), <certainty score>, <brief explanation>
        
        Example Outputs:
        - YES, 85, References Afghan diaspora in name and mission.
        - NO, 60, General Christian outreach with no diaspora focus.
        - YES, 90, Web search confirms direct immigrant legal aid services.
        
        Examples:
        
        Classified as NO:
        1. THE@CHURCH IN OUR LORD JESUS CHRIST REVIVAL OUTREACH (Generic religious, no diaspora reference)
        2. INTERNATIONAL ANTIOCH MINISTRIES INC (“International” and “Ministries” are generic, no ethnic marker)
        3. LADIES AUXILIARY OF MISSION SANTA CLARA CHARITIES (No ethnic focus in name or mission)
        4. EDWARD L & ADDIE M SOULE FOUNDATION (Named after individuals, no diaspora indicator)
        5. GOLDEN RETRIEVERS IN CYBERSPACE (Unrelated to immigration or diaspora)
        6. ENTERPRISE NETWORK OF SILICON VALLEY (Business-focused, no clear immigrant relevance)
        
        Classified as YES:
        1. SESA WORUBAN INCORPORATED (References African diaspora term "Woruban")
        2. KULKARNI FOUNDATION (Indian surname, likely tied to Indian diaspora support)
        3. AFGHAN COALITION (Explicitly serves Afghan diaspora)
        4. GERMAN SCHOOL OF SILICON VALLEY (Language- and ethnicity-based educational institution)
        5. SINO INDONESIAN AMERICAN VOICE (References a specific Chinese-Indonesian American diaspora group)
        6. SANTA CLARA COUNTY ASIAN LAW ALLIANCE INC (Provides legal aid to the Asian immigrant community)
        7. KOSHISH FOUNDATION (Non-English name, indicating South Asian diaspora ties)
        8. KURSK RELATIVES RELIEF USA FUND (Russian diaspora reference in name and mission)
        9. BAN THE DAO HAI NGOAI (Vietnamese term “Hai Ngoại” = “overseas,” indicating diaspora focus)
        10. KI HYUN JOO AND KYUNG DON JOO FOUNDATION (Korean names indicate support for the Korean diaspora)
        11. NUS AMERICA FOUNDATION INCKIDANGO INC (Foreign-language markers, likely tied to Singaporean or another foreign diaspora group)
        
        Here is the Organization Name: {org_name}

        """)
        # Make the API call
        response = client.responses.create(
            model="gpt-4o",
            tools=[{"type": "web_search_preview", "search_context_size": "low"}],
            tool_choice="required",
            input=prompt,
            temperature=0.0,  # Minimum temperature for deterministic output
            top_p=0.0  # Minimum top_p to limit token selection to the most probable
        )
        print(response)
        # Extract and return the output text
        return {"message": response.output_text}

    except Exception as e:
        return f"An error occurred: {e}"


def lookup_gpt(org_name):
    """
    Fetches information about an organization using OpenAI's Responses API with Web search.

    Args:
        org_name (str): The name of the organization.

    Returns:
        str: Information retrieved about the organization.
    """
    print(f'searching the Web for {org_name} ...')
    try:
        # Define the prompt
        prompt = dedent(f"""
Please conduct a **comprehensive Web search** to gather the **best available information** about the organization {org_name}.
If **direct information is limited**, look for **related or indirect sources** that may provide insights into its 
**mission, activities, or possible affiliations**. Please do the best you can and never say you could not find anything.

### **Output Structure**
Ensure that the final output follows this structured format for clarity and completeness:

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
        # Make the API call
        response = client.responses.create(
            model="gpt-4o-mini",
            tools=[{"type": "web_search_preview", "search_context_size": "low"}],
            tool_choice="required",
            input=prompt,
            temperature=0.0,  # Minimum temperature for deterministic output
            top_p=0.0  # Minimum top_p to limit token selection to the most probable
        )
        # Extract and return the output text
        return response.output_text

    except Exception as e:
        return f"An error occurred: {e}"


def lookup_ds(org_name):
    """
    Fetches information about an organization using DeepSeek's R1 model with Web search capabilities.

    Args:
        org_name (str): The name of the organization.

    Returns:
        str: Information retrieved about the organization.
    """
    print(f'searching the Web for {org_name} ...')
    try:
        # Define the prompt
        prompt = dedent(f"""
        Please conduct a **comprehensive Web search** to gather the **best available information** about the organization {org_name}.
If **direct information is limited**, look for **related or indirect sources** that may provide insights into its 
**mission, activities, or possible affiliations**. Please do the best you can and never say you could not find anything.

### **Output Structure**
Ensure that the final output follows this structured format for clarity and completeness:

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

        # Set up the API request
        api_url = "https://api.deepseek.com/chat/completions"
        deepseek_api_key = os.getenv("DEEPSEEK_API_KEY")
        if not deepseek_api_key:
            return "Error: DEEPSEEK_API_KEY environment variable not set"
        
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {deepseek_api_key}"
        }
        data = {
            "model": "deepseek-reasoner",  # Specify the DeepSeek R1 model
            "messages": [
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt}
            ],
            "stream": False,
            "temperature": 0.0,  # Minimum temperature for deterministic output
        }

        # Make the API call
        response = requests.post(api_url, headers=headers, json=data)
        response.raise_for_status()  # Raise an error for bad status codes

        # Extract and return the output text
        output = response.json()
        return output['choices'][0]['message']['content']

    except Exception as e:
        return f"An error occurred: {e}"


if __name__ == "__main__":
    name = "Islam Care Centre"
    city_= "Ottawa"
    url = "http://www.afnea.com/"
    # info ="Islam Care Centre in Ottawa is a community-focused organization that supports Muslims in the city through various religious, social, and mental health services. Its mission is to provide resources for Muslims to thrive in Ottawa, offering dawah (Islamic information), prayer facilities, Arabic classes, and support for the poor and needy[1]. The centre supports immigrant and diaspora communities by providing Islamic resources, faith-based counseling, and social services for women, children, and seniors[3]. It specifically serves the Muslim community, including immigrant Muslims, by offering support for inmates and providing Islamic materials to non-Muslims[3]. While there is no explicit mention of its nonprofit status, it collaborates with other organizations like Muslim Family Services of Ottawa[5]. Islam Care Centre engages in community events such as public lectures and Eid celebrations[1][3]. There is limited information on its leadership, funding, or public perception, but it operates primarily in downtown Ottawa, serving the local Muslim community[1][3]. The organization maintains an online presence through its website and contact information[3]."
    print("##########################")
    # print(infer(name, info))

# prompt = f"""
#                 **Task**: Determine whether an organization is immigrant-oriented by analyzing its name and Web search results.
#
#                 **Definition**: Immigrant-oriented organizations include:
#                 - Nonprofits and charities providing **direct services** to immigrants.
#                 - Religious, cultural, or ethnic organizations serving diaspora communities.
#                 - Organizations **preserving cultural identity** or offering **community support** to a minority group.
#
#                 **Parameters**:
#                 - Organization name
#                 - Relevant Web data: Retrieved using the Web search tool.
#
#                 **Decision-Making Process** (Follow these steps in order):
#                 1. **Check for explicit ethnic or cultural terms in the organization's name.**
#                    - If the name references an ethnic, cultural, or religious group (e.g., Jewish, Hispanic, Chinese,
#                      Vietnamese, Indian), assume it **likely serves an immigrant community**.
#                    - If the name mentions a **foreign country or language**, prioritize classification as **YES** unless
#                      evidence suggests otherwise.
#
#                 2. **Verify nonprofit or charity status.**
#                    - If the organization is a **registered nonprofit or charity** and serves a specific ethnic or cultural
#                      group, classify as **YES** unless proven otherwise.
#
#                 3. **Use Web search results to confirm services and mission.**
#                    - Look for **direct references** to immigrant support, such as:
#                      - Language training, labor market assistance, refugee services, cultural adaptation programs.
#                    - If no direct immigrant-related services are mentioned, consider:
#                      - Cultural preservation, community-building, religious services for ethnic minorities.
#
#                 4. **Prioritize evidence in the following order**:
#                    - **Strongest Indicator**: Direct immigrant-related services → **YES**
#                    - **Moderate Indicator**: Ethnic/cultural group, diaspora focus → **YES**
#                    - **Weakest Indicator**: General community service without clear ethnic or diaspora ties → **NO**
#
#                 **Important**:
#                 - **Organizations supporting diaspora communities (Jewish, Hispanic, Chinese, Vietnamese, Indian, etc.)
#                   should be classified as YES unless strong evidence suggests otherwise.**
#                 - **Religious or cultural organizations serving historically immigrant minorities should be considered
#                   YES unless explicitly proven otherwise.**
#                 - **If an organization provides services to a foreign country, assume it is linked to diaspora groups
#                   and classify it as YES.**
#
#                 **Output Requirements**:
#                 - Return "YES" if the organization is immigrant-oriented, or "NO" if it is not.
#                 - Return a number that represents the certainty score for this classification.logically it should not be
#                   less than 50 as it is a binary classification. only a single number with no additional sign such as %.
#                 - Provide a **brief, specific explanation** citing the name or Web search evidence.
#
#
#                 **Note**: Strictly return "YES" or "NO" followed by certainty score and a brief explanation, in the same
#                 line and separated by comma
#                 **Here is the Organization Name: {org_name}
#                 """
