from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        name = request.form["name"]
        return redirect(url_for("home", name=name))

    name = request.args.get("name")

    return render_template("index.html", name=name)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
