import requests
import json
from datetime import datetime
import os


def fetch_crypto_data():
    
    # Extract live cryptocurrency data from CoinGecko API

    # API endpoint
    url = "https://api.coingecko.com/api/v3/coins/markets"

    # Query parameters
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": 10,
        "page": 1,
        "sparkline": "false"
    }

    try:
        # Send GET request
        response = requests.get(url, params=params)

        # Check response status
        print("Status Code:", response.status_code)

        if response.status_code == 200:
            # Convert response to JSON
            data = response.json()

            print("Records fetched: ",len(data))

            #save raw data

            #create folder if not exists
            raw_folder="data/raw"
            os.makedirs(raw_folder, exist_ok=True)

            #create timestamp
            timestamp = datetime.now().strftime("%y-%m-%d_%H_%M-%S")

            #file name
            file_path=f"{raw_folder}/crypto_{timestamp}.json"

            #save json file
            with open(file_path,"w") as f:
                json.dump(data, f, indent=4)

            print("Raw data saved at: ", file_path)

            return data

        else:
            print("API request failed!")
            return None

    except Exception as e:
        print("Error occurred while fetching data:", str(e))
        return None


# Run function (for testing)
if __name__ == "__main__":
    fetch_crypto_data()