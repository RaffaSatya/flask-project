from flask import Flask as flask
from flask import render_template as rt
from flask_scss import Scss as css
from flask_sqlalchemy import SQLAlchemy as sql

app = flask(__name__)

@app.route("/")
def index():
    return rt("index.html")

if __name__  in "__main__":
    app.run(debug=True)