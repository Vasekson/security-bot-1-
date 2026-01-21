from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Security Bot 3000 running"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8080)))
