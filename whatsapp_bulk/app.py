"""Flask app: config, upload dir, register API blueprint."""
import os
from flask import Flask

from config import UPLOAD_DIR
from api import bp as api_bp

app = Flask(__name__)
app.register_blueprint(api_bp)
os.makedirs(UPLOAD_DIR, exist_ok=True)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
