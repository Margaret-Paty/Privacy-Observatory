# Privacy Observatory

## Overview

The purpose of this project is ultimately be able to measure the privacy level of a website based on the fingerprinting, tracking, and profiling cookies and information they track and send. 

## Current Functionality

Currently, this project has the functionality to collect and report the requests and responses sent and received from a given URL the user selects. 

## Project Structure

```text
src/
    crawler.py
    main.py
    models.py
    parser.py
    utils.py
```

## Module | Purpose
- crawler.py | contains the functions that inspect and collect data on web pages
- main.py | selects the URL and puts all functionality together
- models.py | contains data models and classes for information collected from pages
- parser.py | contains functions used for dealing with URLs
- utils.py | contains general helper functions

## Future Functionality Goals
- Breakdown of type of information collected by websites
- Browser extension or similar interface to allow quick analysis
- Determination of privacy level based on the information collected by the website

