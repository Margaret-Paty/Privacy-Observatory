from src.crawler import inspect_page 
from src.storage.csv_storage import store_requests
url = "https://drive.google.com" 

def main(): 
    requests = inspect_page(url) 
    store_requests(requests, url)
    print("done")


if __name__ == "__main__": 
    main()