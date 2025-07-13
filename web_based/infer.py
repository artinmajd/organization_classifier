from textwrap import dedent
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()


def infer_immigrant_oriented(org_name, org_info, country):
    try:
        # Define the prompt
        prompt = dedent(f"""
        Analyze the provided information about the organization "{org_name}" and determine whether it is immigrant-oriented.
        Note: The organization is based in **{country}**. so if the organization's target demographic mentions people from somewhere else
        it is very likely to be an immigrant organization.
        
        Below is the information retrieved about the organization:
        {org_info}
        
        ---
        
        ### **Definition**:
        An immigrant-oriented organization either:
        - Primarily serves immigrant or diaspora communities, or
        - Offers **dedicated services, programs, or representation** for specific cultural, ethnic, or immigrant populations.
        
        This includes, but is not limited to:
        - Nonprofits and charities providing **direct services** to immigrants (e.g., legal aid, ESL, housing, employment help).
        - **Religious, cultural, or ethnic organizations** serving or representing diaspora communities.
        - Groups that **preserve cultural identity**, support **diaspora networking**, or provide **community-based cultural activities**.
        
        ---
        
        ### **Classification Criteria**:
        
        #### 1. **Keyword Indicators in the Name**:
        Check whether the organization’s name includes terms like:
        `immigrant`, `refugee`, `migrant`, `settlement`, `newcomer`, `diaspora`, `integration`, `multicultural`.
        - Presence of these terms in the name is a **strong indicator** of immigrant orientation.
        - These organizations **MUST** be classified as **YES**, unless strong contradictory evidence is found.
        
        #### 2. **Ethnic, Cultural, or Diaspora Signals**:
        Look for:
        - Mentions of **ethnic, national, religious, or cultural identities** (e.g., Indian, Afghan, Jewish, Arab, Korean, Ukrainian).
        - Names of **foreign countries, languages, or culturally significant terms** (e.g., “Hispanic”, “Woruban”, “Hai Ngoai”).
        
        These should be treated as **strong indicators** of immigrant orientation. If such markers are present and **no explicit contradiction is found**, classify as **YES**.
        
        #### 3. **Nonprofit/Charity Status**:
        If the organization is a **registered nonprofit or charity** and serves a cultural/ethnic/religious group, classify it as **YES**, unless clearly unrelated to immigrants or diaspora.
        
        #### 4. **Service and Mission Details**:
        - If direct services for immigrants are provided (language training, legal help, resettlement aid, etc.), classify as **YES**.
        - If not, but the organization supports **cultural, linguistic, or religious activities** tied to minority or diaspora communities, classify as **YES**.
        - Only if the organization is **purely general-purpose with no ethnic/cultural ties**, classify as **NO**.
        
        ---
        
        ### **Important Considerations**:
        - **Do not be overly conservative when classifying an organization as YES.**
        If the information is ambiguous, it is better to classify as YES and allow for potential false positives than to incorrectly exclude immigrant-oriented organizations.
        - If **name or mission references diaspora, ethnic, or immigrant communities**, classify as **YES** unless there is compelling evidence to the contrary.
        - **Cultural, religious, or regional associations serving non-majority communities** should generally be classified as **YES**.
        - If the organization **supports or partners with immigrant-focused groups**, this is relevant and should **weigh positively**.
        - If the organization only **generically supports everyone**, without focus on immigrants or cultural groups, consider it **NO**.
        - If the organization **operates in or is tied to another country**, this is often a diaspora signal and should be classified as **YES**.
        - Organizations with cross-border or multicultural missions that include support for immigrants **either in Canada or as part of global diaspora networks** should be classified as YES.
        
        ---
        
        ### **Output Format**:
        - Return **YES** or **NO** indicating whether the organization is immigrant-oriented. the answer must strictly start with 
        either Yes or NO. no other styles or punctuations.
        - Return a **certainty score** as a number from 50–100 (no % sign).
        - Provide a **concise explanation** citing specific evidence (name, mission, services, community served, etc.).
        -All the above section must be separated by a single comma as the following example.
        
        **Example**:  
        YES, 85, Name includes “Integration” and web info shows support for Afghan community in Toronto.
        
                """)

        prompt_NY = dedent(f"""
        Analyze the provided information about the organization "{org_name}" and determine whether it is immigrant-oriented.
        
        Note: The organization is based in the **USA**, so any reference to **foreign languages, cultural traditions, religious communities, ethnic identities, international foundations, or diaspora affiliations** is a strong signal that it may serve an immigrant or diaspora population — even if this is not explicitly stated in the website or mission.
        
        Below is the information retrieved about the organization:
        {org_info}
        
        ---
        
        ### DEFINITION:
        An immigrant-oriented organization is one that:
        - Primarily serves immigrant or diaspora communities, or
        - Represents, supports, or promotes cultural, ethnic, or religious identities not native to the USA.
        
        This includes:
        - Nonprofits offering direct services to immigrants (e.g., ESL, legal aid, job help)
        - **Ethnic, religious, or cultural associations**, regardless of whether they label themselves as "immigrant-serving"
        - **Family foundations, religious ministries, philosophical societies, or cultural centers** tied to non-majority or foreign communities
        - Organizations referencing a **foreign place**, **diaspora term**, **ethnic surname**, or **non-English phrase** in their name
        
        ---
        
        ### CLASSIFICATION CRITERIA:
        
        1. **Name-Based Signals** (High Priority):
        - If the organization's name includes:
          - Foreign place names (e.g., "Kanpur", "San Jose Elim", "Woruban")
          - Religious, spiritual, or philosophical terms (e.g., “Bodhi”, “Rosacruz”, “Bahais”, “Vajradhatu”, “Datta Sahaj”)
          - Non-English phrases or culturally distinctive surnames (e.g., “Kulkarni”, “Mobedshahi”, “Xu”, “Chen”)
          - Institutional affiliations from other countries (e.g., “IIT”, “SVCE”, “NUS”)
          → classify as **YES** unless there is very strong contradictory evidence
        
        2. **Cultural or Diaspora Association**:
        - If the organization is focused on a **non-Western or minority cultural group**, assume YES
        - This includes Buddhist, Hindu, Muslim, Jewish, Latin American, African diaspora, and Asian communities
        
        3. **Service Ambiguity**:
        - If the website or mission statement is vague, generic, or not directly immigrant-serving — but the name or context suggests cultural linkage — still classify as YES
        - Do NOT default to NO based solely on missing or broad descriptions
        
        4. **Family Foundations or Endowments**:
        - If the name includes culturally distinctive surnames and the organization is a nonprofit, trust the naming pattern and classify as YES unless clearly shown otherwise
        
        ---
        
        ### CLASSIFICATION GUIDANCE:
        
        - If in doubt, favor a **YES classification when cultural/ethnic markers are present**
        - It is not necessary for immigrant services to be explicitly mentioned if cultural affiliation is clear
        - Organizations involved in **spirituality, community building, heritage, language immersion, cultural preservation, or philosophical outreach** often indicate diaspora ties
        - Classify as NO only when the name and the website **both** lack any cultural, ethnic, or international reference
        
        ---
        
        ### OUTPUT FORMAT:
        
        Return a single line with three comma-separated components:
        1. "YES" or "NO" (no punctuation or extra text)
        2. Certainty score (50–100)
        3. A short justification citing the name, affiliations, or web cues
        
        **Example**:  
        YES, 90, Name includes “Bahais” and references to spiritual community suggest diaspora or religious minority context.
        
        """)

        # Make the API call
        response = client.responses.create(
            model="gpt-4o",
            input=prompt,
            temperature=0.0,  # Minimum temperature for deterministic output
        )
        # Extract and return the output text
        return response.output_text

    except Exception as e:
        return f"An error occurred: {e}"


def infer_service(org_name, org_info):
    try:
        # Define the prompt
        prompt = dedent(f"""
        Based on the information provided below about the organization "{org_name}", determine the **main type of service** it provides.

        ---
        ### Information about the organization:
        {org_info}

        ---
        ### INSTRUCTION:
        - Your goal is to identify the **primary type of service** the organization offers.
        - Only return **one concise term**, such as:
          `education`, `employment`, `legal aid`, `housing`, `health`, `religious`, `youth`, `cultural`, `social support`, `community outreach`, `refugee support`, `language training`, etc.
        - Choose the **most specific and relevant term**.
        - If multiple services are mentioned, pick the one that appears to be the **main focus** or is mentioned first.
        - If **no service information** is clearly available, return: `unknown`
        - Do **not** return a sentence or explanation. **Only one lowercase term.**

        ---
        ### Output format:
        Return a single word (lowercase) like:
        education
        legal aid
        housing
        cultural
        unknown

        """)

        # Make the API call
        response = client.responses.create(
            model="gpt-4o",
            input=prompt,
            temperature=0.0,  # Deterministic output
        )
        return response.output_text.strip().lower()

    except Exception as e:
        return f"An error occurred: {e}"


def infer_ethnicity_representation(org_name, org_info):
    try:
        prompt = dedent(f"""
        Based on the information below about the organization "{org_name}", determine whether it is **affiliated with or represents** a specific **ethnic, cultural, national, or religious group**.

        ---
        Organization Information:
        {org_info}
        ---

        ### INSTRUCTIONS:
        - If the organization clearly supports or is affiliated with an **ethnic, religious, cultural, or national group** (e.g., Jewish, Afghan, Tamil, Korean), return the name of that group in **lowercase**.
        - Only return **one** group — the **most clearly represented one** based on the name or mission.
        - If there are multiple mentions, choose the one that appears most central or frequently referenced.
        - If **no group** is referenced in the name or the info, return **None**.
        - Do **not** return any full sentences, just a single lowercase term or `None`.

        ---
        ### OUTPUT FORMAT:
        - If the group is found:  
          jewish  
          korean  
          latino  
        - If no group is clearly represented:  
          None
        """)

        response = client.responses.create(
            model="gpt-4o",
            input=prompt,
            temperature=0.0,
        )
        return response.output_text.strip().lower()

    except Exception as e:
        return f"An error occurred: {e}"
