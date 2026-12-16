from flask import Flask, jsonify
from uptime_checker import load_urls, check_url
import csv

app = Flask(__name__)
@app.route("/status")
def status():
    urls = load_urls()
    latest = {}
    for url in urls:
        status = check_url(url)
        latest[url]=status
    return jsonify(latest)

@app.route("/ping")
def alive():
    return {"status":"ok"}

if __name__ == "__main__":
    app.run(port=5002)
    


