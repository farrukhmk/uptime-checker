import csv
from datetime import datetime
import requests
import time

#urls = ["https://www.google.com", "http://127.0.0.1:5001/ping", "http://127.0.0.1:5001/slow"]


def check_url(url):
            try:
                headers = {"User-Agent": "Mozilla/5.0"}
                response=requests.get(url, timeout=3, headers=headers)
                print(response.status_code)
                if response.status_code >= 200 and response.status_code < 300:
                    status = "UP"
                    print(status)
                else:
                    status = "DOWN"
                    print(status)

            except requests.exceptions.Timeout:
                status = "TIMEOUT"
                print (status)

            except requests.exceptions.ConnectionError:
                status = "DOWN"
                print (status)
            return status

def log_result(url, status):
    with open("log.csv", "a", newline="") as f:
            writer=csv.writer(f)
            writer.writerow ([datetime.now(), url, status])

def load_urls():
    with open("urls.txt", "r") as f:
        urls = []
        for line in f:
            l=line.strip()
            urls.append(l)
    return urls


if __name__ == "__main__":

    urls = load_urls()

    while True:
        for url in urls:
            status = check_url(url)
            log_result(url, status)
        time.sleep(10)
        