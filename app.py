# Simple Flask app for learning Docker + CI/CD
# Author: Manish Kushwah
# Created: 2025

from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def hello():
    name = os.getenv("DEVOPS_NAME", "DevOps Learner")
    return f"Hello, {name}! — Welcome to DevOps starter."

if __name__ == "__main__":
    # Run on 0.0.0.0 so container exposes it correctly
    app.run(host="0.0.0.0", port=5000, debug=False)

