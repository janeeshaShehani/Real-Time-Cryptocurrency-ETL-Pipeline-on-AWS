import psycopg2
import pandas as pd


def load_to_postgres(df):
    """
    Load transformed crypto data into PostgreSQL
    """

    try:
        # -------------------------
        # STEP 1: Connect DB
        # -------------------------
        conn = psycopg2.connect(
            host="localhost",
            database="crypto_db",
            user="postgres",
            password="123456",
            port=5433
        )

        cursor = conn.cursor()

        print("Database connected successfully")

        # -------------------------
        # STEP 2: Insert Data
        # -------------------------
        for index, row in df.iterrows():

            cursor.execute("""
                INSERT INTO crypto_prices (
                    coin_id, symbol, name,
                    current_price, market_cap,
                    total_volume, price_change_24h,
                    last_updated, etl_timestamp
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                row["coin_id"],
                row["symbol"],
                row["name"],
                row["current_price"],
                row["market_cap"],
                row["total_volume"],
                row["price_change_24h"],
                row["last_updated"],
                row["etl_timestamp"]
            ))

        # -------------------------
        # STEP 3: Commit changes
        # -------------------------
        conn.commit()

        print("Data inserted successfully")

        # Close connection
        cursor.close()
        conn.close()

    except Exception as e:
        print("Error while loading data:", str(e))