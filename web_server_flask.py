from flask import Flask
import time


app=Flask(__name__)
@app.route("/ping")
def ping():
    return "ok"

@app.route("/slow")
def slow():
    time.sleep(5)
    return "ok"

    
if "__main__" == __name__:
   app.run(port=5001)