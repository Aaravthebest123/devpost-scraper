import requests

BASE_URL = "https://devpost.com/api/hackathons"

def fetch_hackathons(page=1, status=None, search=None):
    params = {"page": page}

    if status is not None:
        params["status[]"] = status

    if search is not None:
        params["search"] = search

    response = requests.get(BASE_URL, params=params)
    response.raise_for_status()

    return response.json()
