\# Devpost Hackathons Scraper  

Operations Programming Take-Home Task — Section 1, Project 1



This project replicates the network requests from the Devpost Hackathons page using the same API discovered in Chrome DevTools. It supports command-line filters and saves results into a JSON file.



---



\## Features

\- Fetches Devpost hackathons from the official API

\- Supports filters:

&nbsp; - Page number

&nbsp; - Status: open, upcoming, closed

&nbsp; - Search keyword

\- Saves formatted JSON to `results.json`

\- Terminal-based (no frontend required)



---



\## How It Works

Using Chrome DevTools → Network → XHR/Fetch, we captured this API endpoint:



https://devpost.com/api/hackathons



This program recreates that request using Python's `requests` library and exposes filters through a simple command-line interface.



---



\## Installation

Install the required dependency:



pip install requests





Make sure you have Python 3 installed.



---



\## Usage



\### Default (page 1)

python main.py





\### Fetch a specific page

python main.py --page 5





\### Filter by hackathon status

python main.py --status open

python main.py --status upcoming

python main.py --status closed





\### Search keyword

python main.py --search AI

python main.py --search robotics





\### Combine multiple filters

python main.py --page 2 --status open --search game



---



\## Output

All output is saved to:



results.json

