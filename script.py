import requests
import os
from dotenv import load_dotenv
load_dotenv()

POLYGON_API_KEY = os.getenv("POLYGON_API_KEY")


url = f"https://api.polygon.io/v3/reference/tickers?market=stocks&active=true&order=asc&limit=10&sort=ticker&apiKey={POLYGON_API_KEY}"

response = requests.get(url)
tickers = []

if response.status_code == 200:
    data = response.json()
    for ticker in data["results"]:
        tickers.append(ticker)

        while "next_url" in data:
            response = requests.get(data["next_url"] + f'&apiKey={POLYGON_API_KEY}')
            data = response.json()
            print(data)
            for ticker in data['results']:
                tickers.append(ticker)
    print(tickers)
else:
    print(f"Error: {response.status_code}")
    print(response.text)    
