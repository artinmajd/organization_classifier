from textwrap import dedent

def url_prompt(org_url):
    return dedent( f"""
            Analyze the following organization website and determine whether it is immigrant-oriented.
            Note: The organization is based in **Canada**.
            
            Organization Website URL: "{org_url}"
            
            ---
            
            ### **Definition**:
            An immigrant-oriented organization either:
            - Primarily serves immigrant or diaspora communities, or
            - Offers **dedicated representation, programs, or services** for specific cultural, ethnic, or immigrant populations.
            
            This includes, but is not limited to:
            - Nonprofits and charities providing **direct services** to immigrants (e.g., legal aid, ESL classes, settlement assistance, job readiness training).
            - **Religious, cultural, or ethnic organizations** that represent or support diaspora communities.
            - Groups that **preserve cultural identity**, promote **diaspora engagement**, or facilitate **ethnic community support**.
            
            ---
            
            ### **Classification Criteria (Based on Website Content)**:
            
            #### 1. **Services or Programs Mentioned**:
            - Look for direct mentions of **immigrant-focused services**, such as:
              - Settlement assistance, newcomer support, refugee help, English language learning, integration programs, etc.
            - These are **strong signals** that the organization is immigrant-oriented.
            
            #### 2. **Community or Demographic Focus**:
            - Check if the organization’s mission, about page, or services reference specific **ethnic, national, or religious groups** (e.g., Tamil, Jewish, Korean, Muslim, Chinese).
            - Also check for phrases like: *serving the newcomer community*, *supporting diaspora populations*, or *helping ethnic minorities*.
            
            #### 3. **Cultural Identity and Diaspora Support**:
            - Organizations that promote **language preservation, cultural heritage, faith-based guidance**, or community events for diaspora groups are generally immigrant-oriented.
            - This is especially relevant for minority or immigrant-linked communities in Canada.
            
            #### 4. **International or Diaspora Clues**:
            - If the site mentions work involving **foreign countries**, **diaspora engagement**, or **dual-language content**, that suggests a strong link to immigrant/diaspora populations.
            - Consider this strong evidence, unless the focus is explicitly unrelated to immigration or culture.
            
            #### 5. **Website Language and Structure**:
            - Pay attention to use of foreign-language text, translated pages, or multicultural visuals/logos.
            - These can support classification as YES, especially when paired with any community-oriented mission.
            
            ---
            
            ### **Important Considerations**:
            - **Do not be overly conservative when classifying an organization as YES.**  
              If the web content is unclear or partial, lean toward classifying as YES — it is better to have false positives than to miss organizations serving immigrants.
            - Ethnic, linguistic, religious, or diaspora cues on the website should be **trusted as indicators**, especially if they appear alongside any community or nonprofit framing.
            - If the organization provides services to or in another country, this often reflects a diaspora connection — classify as YES unless explicitly contradicted.
            - Avoid penalizing organizations that use broad, inclusive language (e.g., “everyone is welcome”) if the **context or services still clearly support immigrants**.
            
            ---
            
            ### **Output Format**:
            - Return **YES** or **NO** indicating whether the organization is immigrant-oriented. The answer must strictly start with **YES** or **NO**, with no additional formatting or punctuation.
            - Return a **certainty score** as a number from 50–100 (no percentage sign).
            - Provide a **concise explanation** that explains your reasoning **based only on the content of the website**.
            - If the answer is YES then quote the exact phrase from which you concluded the YES label.
            - All three components must be separated by a **single comma**.
            
            **Example**:  
            YES, 90, Website highlights refugee services and newcomer settlement programs for the Somali community in Ontario.
            """)
