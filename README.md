# Privacy Observatory

## Overview

The purpose of this project is ultimately be able to measure the privacy level of a website based on the fingerprinting, tracking, and profiling cookies and information they track and send. 

## Current Functionality

Currently, this project has the functionality to collect and report the requests and responses sent and received from a given URL the user selects. It then saves all of the requests from a crawl into a csv file so that they can be examined.

## Project Structure

```text
src/
    models/
        request.py
    storage/
        csv_storage.py
    crawler.py
    main.py
    parser.py
    utils.py
```

## Module | Purpose
- crawler.py | contains the functions that inspect and collect data on web pages
- main.py | selects the URL and puts all functionality together
- models/ | contains data models and classes for information collected from pages
- storage/ | contains files that allow data from crawls to be stored
- parser.py | contains functions used for dealing with URLs
- utils.py | contains general helper functions

## Future Functionality Goals
- Breakdown of type of information collected by websites
- Browser extension or similar interface to allow quick analysis
- Determination of privacy level based on the information collected by the website

