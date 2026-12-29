from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to DevOps CI/CD Project",
        "status": "Application Running",
        "technology": "Python Flask"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    }), 200

@app.route("/about")
def about():
    return jsonify({
        "project": "End-to-End CI/CD Pipeline",
        "tools": [
            "Linux",
            "Git",
            "GitHub",
            "Docker",
            "Kubernetes",
            "Terraform",
            "Jenkins",
            "Bash"
        ]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

