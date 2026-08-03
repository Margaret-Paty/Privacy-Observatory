from dataclasses import dataclass
# Models for tracking data returned

# Class for requests, currently being used for responses as well
@dataclass
class RequestData:
    url: str
    domain: str
    resource_type: str
    method: str
    status: int 
    first_party: bool