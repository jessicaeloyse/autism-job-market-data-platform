import requests

APP_ID = "6b28c64d"
APP_KEY = "fda728414c301fa02351f007e402a7a9"
url = f"https://api.adzuna.com/v1/api/jobs/br/search/1"
params = {"app_id": APP_ID, "app_key": APP_KEY, "results_per_page": 10, "what": "autism"}

resp = requests.get(url, params=params)
print(resp.status_code)
print(resp.json())