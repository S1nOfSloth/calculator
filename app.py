from flask import Flask, redirect, render_template, request, url_for

import database
from calculator import calculate

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = error = None
    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            result = calculate(a, b, request.form["op"])
            database.add(f"{a} {request.form['op']} {b} = {result}")
        except (ValueError, ZeroDivisionError, OverflowError) as e:
            error = f"Ошибка: {e}"
    return render_template("index.html", result=result, error=error,
                           history=database.latest())


@app.post("/clear")
def clear():
    database.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run()
