import requests

def search_wikipedia(query: str):

    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{query.replace(' ', '_')}"

    try:
        response = requests.get(url)
        data = response.json()

        return data.get("extract", "")

    except Exception as e:
        return f"Error: {e}"