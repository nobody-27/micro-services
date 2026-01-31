"""Run Flask API. Port and host moved here from app.py."""
from app import app
from config import PORT

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=PORT, debug=True)
