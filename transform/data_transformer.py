import json
import pandas as pd
from datetime import datetime


def transform_crypto_data(file_path):
    """
    Transform raw crypto JSON into structured DataFrame
    """

    try:
        # Load raw JSON file
        with open(file_path, "r") as f:
            raw_data = json.load(f)

        print("Raw records loaded:", len(raw_data))

        cleaned_data = []

        for coin in raw_data:
            cleaned_data.append({
                "coin_id": coin.get("id"),
                "symbol": coin.get("symbol"),
                "name": coin.get("name"),
                "current_price": coin.get("current_price"),
                "market_cap": coin.get("market_cap"),
                "total_volume": coin.get("total_volume"),
                "price_change_24h": coin.get("price_change_percentage_24h"),
                "last_updated": coin.get("last_updated"),
                "etl_timestamp": datetime.now()
            })

        df = pd.DataFrame(cleaned_data)

        print("Transformation completed. Rows:", len(df))

        return df   # IMPORTANT FIX

    except Exception as e:
        print("Transform error:", str(e))
        return None