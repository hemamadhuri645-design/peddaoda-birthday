
from flask import Flask, send_from_directory, abort
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

@app.route("/")
def home():
    return send_from_directory(BASE_DIR, "index.html")

@app.route("/static/photos/<filename>")
def photos(filename):
    allowed = [f"photo{i}.jpg" for i in range(1, 8)]
    if filename not in allowed:
        abort(404)
    return send_from_directory(BASE_DIR, filename)

@app.route("/static/music/birthday.mp3")
def music():
    return send_from_directory(BASE_DIR, "birthday.mp3")

if __name__ == "__main__":
    app.run()
