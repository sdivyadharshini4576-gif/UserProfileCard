
from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    name = request.form.get("name")
    bio = request.form.get("bio")
    image = request.form.get("image")

    return render_template(
        "index.html",
        name=name,
        bio=bio,
        image=image
    )

if __name__ == "__main__":
    app.run(debug=True)
