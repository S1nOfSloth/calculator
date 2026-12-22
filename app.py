from flask import Flask, render_template, request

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
        except (ValueError, ZeroDivisionError, OverflowError) as e:
            error = f"Ошибка: {e}"
    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run()
