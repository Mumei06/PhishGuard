from flask import Flask, request, jsonify, render_template
from src.web_backend import analyze_url

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return render_template("index.html")


@app.route("/api/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    url = data.get("url", "")

    if not isinstance(url, str) or not url.strip():
        return jsonify({"success": False, "error": "Please enter a valid URL."}), 400
    if len(url) > 2048:
        return jsonify({"success": False, "error": "URL is too long."}), 400

    try:
        result = analyze_url(url)
        return jsonify(result), 200 if result.get("success") else 400
    except Exception:
        app.logger.exception("URL analysis failed")
        return jsonify({"success": False, "error": "Analysis failed. Please try again."}), 500


if __name__ == "__main__":
    # Local development only. Disable debug before deployment.
    app.run(debug=True)
