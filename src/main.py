from crawler import inspect_page 
url = "https://drive.google.com" 

def main(): 
    requests = inspect_page(url) 
    for request in requests: 
        print(request) 

if __name__ == "__main__": 
    main()