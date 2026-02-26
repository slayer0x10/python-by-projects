from flask import Flask, render_template, request
from yt import sanitize_and_get_info

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def main():
    if request.method == "POST":
        input_text = request.form["playlist_link"]

        output = sanitize_and_get_info(input_text)
        return render_template("index.html", output=output)

    return render_template("index.html")
