import os
from flask import Flask, jsonify, render_template_string

app = Flask(__name__)

def is_feature_enabled():
    value = os.getenv("FEATURE_NEW_DASHBOARD", "false")
    return value.lower() in ("true", "1", "yes", "on")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Feature Flag Demo</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            margin: 60px;
            background: #f4f4f4;
        }
        .container {
            background: white;
            padding: 30px;
            border-radius: 10px;
            max-width: 600px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1 id="app-title">{{ title }}</h1>
        <p id="feature-status"
           data-enabled="{{ 'true' if enabled else 'false' }}">
           New Dashboard Feature:
           {{ 'ENABLED' if enabled else 'DISABLED' }}
        </p>
        <p>{{ message }}</p>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    enabled = is_feature_enabled()

    return render_template_string(
        HTML,
        enabled=enabled,
        title="New Dashboard" if enabled else "Classic Dashboard",
        message="Feature flag demonstration application"
    )

@app.route("/api/flags")
def flags():
    return jsonify({
        "new_dashboard": is_feature_enabled()
    })

@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200

@app.route("/api/data")
def data():
    return jsonify({
        "message": "Application is working",
        "feature_enabled": is_feature_enabled()
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
