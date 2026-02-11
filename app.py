from flask import Flask, render_template, request, jsonify
import validators
import re
from urllib.parse import urlparse

app = Flask(__name__)


def detect_phishing(url):
    score = 0
    reasons = []

    # Check valid URL
    if not validators.url(url):
        return "Invalid URL", ["The entered text is not a valid URL."]

    parsed = urlparse(url)
    domain = parsed.netloc.lower()

    # Rule 1: HTTPS check
    if not url.startswith("https"):
        score += 2
        reasons.append("Website is not using secure HTTPS.")

    # Rule 2: Suspicious keywords
    keywords = ["login", "verify", "bank", "secure", "update", "free", "offer", "paypal"]
    for word in keywords:
        if word in url.lower():
            score += 1
            reasons.append(f"Suspicious keyword detected: {word}")

    # Rule 3: Long URL
    if len(url) > 60:
        score += 1
        reasons.append("URL length is unusually long.")

    # Rule 4: Too many dots in domain
    if domain.count(".") > 3:
        score += 1
        reasons.append("Domain structure looks suspicious.")

    # Final classification
    if score >= 4:
        result = "Phishing"
    elif score >= 2:
        result = "Suspicious"
    else:
        result = "Safe"

    return result, reasons


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()
    url = data.get("url", "")

    result, reasons = detect_phishing(url)

    return jsonify({
        "result": result,
        "reasons": reasons
    })


if __name__ == "__main__":
    app.run(debug=True)