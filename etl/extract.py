import requests
import pandas as pd
from utils.logger import logger


def extract_data():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)

    # Check if API worked
    if response.status_code != 200:
        raise Exception(f"API failed with status code {response.status_code}")

    data = response.json()

    # Convert to DataFrame
    df = pd.DataFrame(data)

    #print("✅ Data Extracted Successfully")
    logger.info("Data Extracted Successfully")
    print(df.head())
    df.to_csv("data/raw/raw_data.csv", index=False)
    return df