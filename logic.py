import requests
import urllib3

urllib3.disable_warnings()

def get_quote():
    url = "https://api.quotable.io/random"

    response = requests.get(url, verify=False)

    if response.status_code == 200:
        data = response.json()
        return data["content"], data["author"]

    return None, None