from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def leap_year():
    result = ""
    year = ""
    if request.method == "POST":
        year = request.form["year"]
        y = int(year)
        if (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0):
            result = "Leap Year"
        else:
            result = "Not a Leap Year"
    return render_template("index.html", result=result, year=year)

if __name__ == "__main__":
    app.run(port=5000)
