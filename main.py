from flask import Flask as flask
from flask import render_template as rt
from flask_scss import Scss as css
from flask_sqlalchemy import SQLAlchemy as sql
from datetime import datetime
from flask import redirect, request

app = flask(__name__)
css(app)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
db = sql(app)

class task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(100), nullable=False)
    complete = db.Column(db.Integer, default=0)
    created = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self) -> str:
        return f"task{self.id}"


@app.route("/", methods=["POST","GET"])
def index():
    if request.method == "POST":
        current_task = request.form['content']
        new_task = task(content=current_task)
        try:
            db.session.add(new_task)
            db.session.commit()
            return redirect("/")
        except Exception as e:
            print(f"ERROR: {e}")
            return f"ERROR: {e}"
    else:
        tasks = task.query.order_by(task.created).all()
        return rt("index.html", tasks = tasks)

if __name__  in "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)