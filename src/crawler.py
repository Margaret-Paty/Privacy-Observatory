from playwright.sync_api import sync_playwright
from src.models.request import RequestData
import src.parser as parser
# This file is all the methods to actually examine what is going on any given webpage

# sets up listeners
def inspect_page(url): 
    requests = []
    request_lookup = {}
    with sync_playwright() as p:
        browser = p.chromium.launch() 
        page = browser.new_page() 
        domain = parser.extract_domain(url)

        register_request_listener(page, requests, request_lookup, domain)
        register_response_listener(page, request_lookup)

        load_page(page, url)

        browser.close()
    return requests

# Loads the page from the URL
def load_page(page, url): 
    page.goto(url)

# Sets up request listener, tracks all requests from given page
def register_request_listener(page, requests, lookup, page_domain):
    def handle_request(request):
        request_domain = parser.extract_domain(request.url)

        request_data = RequestData(
            url=request.url,
            domain=request_domain,
            resource_type=request.resource_type,
            method=request.method,
            status=None,
            first_party=parser.is_first_party(page_domain, request_domain)
        )

        requests.append(request_data)
        lookup[request.url] = request_data
    page.on("request", handle_request)

# Sets up response listener, tracks all responses from given page
def register_response_listener(page, lookup):
    def handle_response(response):
        
        request_data = lookup.get(response.url)

        if request_data is None:
            return

        request_data.status = response.status

    page.on("response", handle_response)

