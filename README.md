# Uptime Checker

Checks the site or IP periodically and saves the log in a file. 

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
- Flask is required. In your terminal, install: `pip install flask`
- Run the Status API: `python3 status_api.py`. It shows the latest status of each URL from `log.csv`. Uptime_checker should be running before status api is executed. 
- After running the Status API, open the following on your browser: `http://127.0.0.1:5002/status`
- Sample output: `{"http://127.0.0.1:5001/ping":"DOWN","http://127.0.0.1:5001/slow":"DOWN","https://www.github.com":"UP","https://www.google.com":"UP","https://www.python.org":"UP"}`
- To check if the status api is up, run the following on your browser: `http://127.0.0.1:5002/ping`
- Sample output of Ping API: `{"status":"ok"}`