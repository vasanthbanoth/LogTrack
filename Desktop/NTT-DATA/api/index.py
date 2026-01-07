from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "message": "NTT DATA Automation Backend is running. Note: The CLI features (main.py) are not directly accessible via this web interface yet."
    })

@app.route('/health')
def health():
    return jsonify({"status": "healthy"})
