from urllib.parse import urlparse
# File is general functions for parsing urls 

# Gets the domain from the given url
def extract_domain(url):
    parsed_url = urlparse(url)
    domain = parsed_url.hostname

    if domain is None:
        return None
    
    if domain.startswith("www."):
        domain = domain[4:]

    return domain

# Returns whether the requests are from the page domain or not
def is_first_party(page_url, request_domain):
    page_domain = extract_domain(page_url)
    return page_domain == request_domain


