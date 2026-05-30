from flask import Flask
from flask import render_template

app = Flask(__name__)


@app.route("/")
def hello_world():
    return render_template("home.html")

# pip install flask
# flask run --port 8000
