import json
import os
import requests
from langchain.tools import tool
from bs4 import BeautifulSoup


class SearchTools:

    @tool("Search the internet and scrape content")
    def search_internet(query):
        """Useful to search the internet about a given topic and return relevant results with content"""
        top_result_to_return = 3
        url = "https://google.serper.dev/search"
        payload = json.dumps({"q": query})
        headers = {
            'X-API-KEY': os.environ.get('SERPER_API_KEY'),
            'content-type': 'application/json'
        }
        try:
            # Perform the initial search
            response = requests.post(url, headers=headers, data=payload)
            response.raise_for_status()
            data = response.json()
            if 'organic' not in data:
                return "No relevant results found."

            results = data['organic']
            full_results = []

            for result in results[:top_result_to_return]:
                try:
                    # Extract the title, link, and snippet
                    title = result.get('title', 'No Title')
                    link = result.get('link', 'No Link')
                    snippet = result.get('snippet', 'No Snippet')

                    # Scrape the content of the webpage
                    page_content = requests.get(link, timeout=10).content
                    soup = BeautifulSoup(page_content, 'html.parser')
                    # Extract paragraphs as main content
                    paragraphs = soup.find_all('p')
                    content = ' '.join([p.get_text() for p in paragraphs[:5]])  # Limit to first 5 paragraphs

                    # Add the result to the list
                    full_results.append(
                        f"Title: {title}\nLink: {link}\nSnippet: {snippet}\nContent: {content}\n-----------------"
                    )
                except Exception as e:
                    # Skip URLs that cause errors during scraping
                    full_results.append(
                        f"Title: {result.get('title', 'No Title')}\nLink: {result.get('link', 'No Link')}\nSnippet: {result.get('snippet', 'No Snippet')}\nContent: Error scraping content: {e}\n-----------------"
                    )
            return '\n'.join(full_results)
        except requests.exceptions.HTTPError as http_err:
            return f"HTTP error occurred: {http_err}"
        except Exception as err:
            return f"An error occurred: {err}"
