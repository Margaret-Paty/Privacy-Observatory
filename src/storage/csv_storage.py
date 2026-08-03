from src.models.request import RequestData
import pandas as pd
from pathlib import Path
from dataclasses import asdict

def store_requests(requests, url):
    request_folder = Path("data/requests")

    records = [
        asdict(request) 
        for request in requests
    ]
    df = pd.DataFrame(records)

    site = url.replace("https://", "").replace("/", "_")
    df.to_csv(request_folder / f"requests_{site}.csv", index=False)

if __name__ == "__main__": 
    store_requests()