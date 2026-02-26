from flask import Flask, render_template
from yt import get_playlist_info, convert_seconds

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def main():
    return render_template("index.html")
