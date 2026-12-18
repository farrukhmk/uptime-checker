# Uptime Checker
Checks the site or IP periodically and saves the log in a file. 

## Live Demo
to demonstrate this, run the following on your browser:
- http://77.114.58.141:8000/ping  returns `{"status":"ok"}`, confirming that the uptime API is up and running
- http://77.114.58.141:8000/status  checks the urls live
- Deployed on AWS EC2 (Ubuntu) behind gunicorn on port 8000. 


## Features
- List your urls in the `urls.txt` file for the script to check. One URL per line. 
- This logs each result (UP/DOWN/TIMEOUT) to a file. It repeats every 10 seconds. 

## Setup
- required python3
- in your terminal, install:
- `pip install requests`

## Usage
- open file `urls.txt`
- write the full url. e.g: `https://www.google.com`.
- put `uptime_checker.py` in the same directory/folder as `urls.txt`.
- on terminal, make sure to be in the same folder as the script. Use command `ls` to list all the required files.
- run the following command for the script: `python3 uptime_checker.py`
- to stop, press ctrl+c.

## Status API
- Install the dependencies: `pip install -r requirements.txt`
- Run the Status API: `python3 status_api.py`
- Open `http://127.0.0.1:5002/status` in your browser. Each time it's called, it reads the URLs in `urls.txt` and checks them live, so the uptime checker doesn't need to be running.
- A URL is UP if it returns a 2xx response code, and DOWN for any other code or no response within 3 seconds.
- Sample output: `{"https://www.amazon.com":"UP","https://www.github.com":"UP","https://www.google.com":"UP","https://www.news.com":"UP"}`
- To check that the Status API itself is up, open `http://127.0.0.1:5002/ping`
- Sample output: `{"status":"ok"}`

