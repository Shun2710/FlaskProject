from flask import Flask, render_template

app = Flask(__name__)

books = [
    "Гаррі Поттер",
    "1984",
    "Маленький принц",
    "Кобзар"
]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/books")
def books_page():
    return render_template("books.html", books=books)

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)