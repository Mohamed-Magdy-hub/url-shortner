from flask import Flask, request, redirect, jsonify
import hashlib

app = Flask(__name__)
db = {}  # simple in-memory storage

def shorten(url):
    short = hashlib.md5(url.encode()).hexdigest()[:6]
    db[short] = url
    return short

@app.route('/shorten', methods=['POST'])
def create_short_url():
    data = request.json
    url = data.get("url")
    if not url:
        return jsonify({"error": "No URL provided"}), 400
    short = shorten(url)
    return jsonify({"short_url": f"http://localhost:5000/{short}"})

@app.route('/<code>')
def redirect_url(code):
    url = db.get(code)
    if url:
        return redirect(url)
    return jsonify({"error": "URL not found"}), 404

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
/bin/bash: line 1: wq: command not found
