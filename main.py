from extract.api_extractor import fetch_crypto_data
from transform.data_transformer import transform_crypto_data
from load.postgres_loader import load_to_postgres
import os


def get_latest_file(folder):
    files = [os.path.join(folder, f) for f in os.listdir(folder)]
    return max(files, key=os.path.getctime)


def run_pipeline():

    print("\n===== ETL PIPELINE STARTED =====\n")

    # STEP 1: Extract (creates raw file)
    fetch_crypto_data()

    # STEP 2: Get latest raw file
    file_path = get_latest_file("data/raw")
    print("Using file:", file_path)

    # STEP 3: Transform
    df = transform_crypto_data(file_path)

    if df is None:
        print("Pipeline stopped due to transform error")
        return

    # STEP 4: Load
    load_to_postgres(df)

    print("\n===== PIPELINE FINISHED =====\n")


if __name__ == "__main__":
    run_pipeline()