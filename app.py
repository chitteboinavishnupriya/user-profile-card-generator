from flask import Flask, jsonify, render_template, request
from urllib.parse import urlparse

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024  # JSON request limit
MAX_BIO_LENGTH = 300


@app.get("/")
def home():
    return render_template("index.html")


@app.post("/profile")
def create_profile():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Please send valid JSON data."), 400

    name = data.get("name")
    bio = data.get("bio")
    image_url = data.get("image_url")

    if not isinstance(name, str) or not name.strip():
        return jsonify(error="Name is required."), 400
    if not isinstance(bio, str) or not bio.strip():
        return jsonify(error="Bio is required."), 400
    if len(bio) > MAX_BIO_LENGTH:
        return jsonify(error=f"Bio must be {MAX_BIO_LENGTH} characters or fewer."), 400
    if not isinstance(image_url, str) or not image_url.strip():
        return jsonify(error="Image URL is required."), 400

    parsed = urlparse(image_url.strip())
    if parsed.scheme != "https" or not parsed.netloc:
        return jsonify(error="Image URL must be a valid URL starting with https://."), 400

    profile = {
        "name": name.strip(),
        "bio": bio.strip(),
        "image_url": image_url.strip(),
    }
    return jsonify(profile=profile, message="Profile created successfully."), 200


@app.errorhandler(413)
def request_too_large(_error):
    return jsonify(error="Request is too large."), 413


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
