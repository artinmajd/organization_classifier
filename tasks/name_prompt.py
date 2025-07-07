from textwrap import dedent


def name_prompt(org_name,country):
    return dedent(f"""
            Analyze the following organization name and determine whether it is immigrant-oriented.
            
            Note: The organization is based in **{country}**.
            
            Organization Name: "{org_name}"
            
            ---
            
            ### DEFINITION:
            An immigrant-oriented organization either:
            - Primarily serves immigrant or diaspora communities, or
            - Offers **dedicated services, cultural representation, or community support** for specific ethnic, cultural, religious, or immigrant populations.
            
            This includes:
            - Nonprofits serving immigrant, refugee, or newcomer groups
            - Religious, linguistic, or cultural organizations tied to diaspora communities
            - Foundations or associations named after foreign countries, minority groups, or culturally distinctive terms
            
            ---
            
            ### CLASSIFICATION CRITERIA:
            
            #### 1. **Direct Keyword Matches**:
            If the name includes any of the following terms:
            `immigrant`, `refugee`, `migrant`, `settlement`, `newcomer`, `diaspora`, `integration`, `multicultural`
            → classify as **YES**, unless there is a very strong reason to override.
            
            Note:
            - Keywords like `integration`, `settlement`, and `multicultural` are **moderate signals**, and should be paired with cultural/ethnic references for a high-certainty YES.
            
            #### 2. **Ethnic, Religious, Cultural, or Diaspora References**:
            If the name includes:
            - **Cultural group names** (e.g., Arab, Somali, Jewish, Tamil, Sikh)
            - **Country or place names** (e.g., Kanpur, Haiti, Korea, Africa)
            - **Diaspora or linguistic identifiers** (e.g., Sino, Woruban, Hai Ngoai)
            - **Foreign religious or philosophical terms** (e.g., Bodhi, Vajradhatu, AMORC, El Shaddai)
            
            → classify as **YES**, even in the absence of generic immigrant keywords.
            
            #### 3. **Culturally Distinct Names or Surnames**:
            If the name includes a **non-English or ethnic-sounding proper noun** or surname (e.g., Xu, Kulkarni, Raheem, Chen, Jain, Luo, Yu, Mobedshahi, Datta, Saptak)
            → classify as **YES** by default. These are strong signals of diaspora identity or affiliation.
            
            #### 4. **Generic or Vague Names**:
            If the organization name is highly general (e.g., “Community Network Fund”) and contains **none** of the above keywords or cultural markers:
            → classify as **NO**
            
            ---
            
            ### IMPORTANT CONSIDERATIONS:
            
            - **Be inclusive**: In the presence of any ethnic, cultural, religious, or linguistic signal — even if subtle — classify as **YES**.
            - **Do not penalize unfamiliar names**: A name that sounds unfamiliar, non-English, or culturally specific is often linked to an immigrant-serving community.
            - It is better to **misclassify a general cultural group as YES** than to miss an actual immigrant-oriented organization.
            - **If the name references spirituality, ethnicity, heritage, foreign institutions, or a diaspora tradition**, classify as YES unless there is strong evidence otherwise.
            
            ---
            
            ### OUTPUT FORMAT:
            
            Return a single line with three comma-separated components:
            1. "YES" or "NO" (no punctuation, no other words)
            2. Certainty score (a number from 50 to 100)
            3. Short justification based on **organization name only**
            
            **Example**:  
            YES, 90, Name includes “Raheem” and indicates cultural or diaspora affiliation.
            """)
