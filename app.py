from flask import Flask, abort, render_template, request

app = Flask(__name__)

BOOKS = [
    {"id": 1, "title": "Cloud Computing Basics", "author": "A. Khan", "price": 1200,
     "category": "Cloud", "summary": "Service models, deployment models and virtualisation."},
    {"id": 2, "title": "Python Web Development", "author": "S. Ahmed", "price": 1500,
     "category": "Programming", "summary": "Routes, templates and forms with Flask."},
    {"id": 3, "title": "DevOps in Practice", "author": "M. Ali", "price": 1800,
     "category": "DevOps", "summary": "Version control, CI/CD pipelines and monitoring."},
    {"id": 4, "title": "Azure App Service Guide", "author": "H. Raza", "price": 1650,
     "category": "Cloud", "summary": "Hosting, configuring and scaling web applications."},
    {"id": 5, "title": "Git and GitHub Handbook", "author": "F. Noor", "price": 950,
     "category": "DevOps", "summary": "Commits, branches, pull requests and collaboration."},
    {"id": 6, "title": "Database Fundamentals", "author": "N. Iqbal", "price": 1350,
     "category": "Programming", "summary": "Tables, keys, queries and normalisation."},
         {"id": 7, "title": "The Alchemist", "author": "Paulo Coelho", "price": 1200,
     "category": "Fiction", "summary": "A shepherd travels in search of treasure."},
]

CATEGORIES = sorted({book["category"] for book in BOOKS})


@app.route("/")
def home():
    query = request.args.get("q", "").strip()
    category = request.args.get("category", "")
    needle = query.lower()
    books = [
        b for b in BOOKS
        if (needle in b["title"].lower() or needle in b["author"].lower())
        and (not category or b["category"] == category)
    ]
    return render_template(
        "index.html", books=books, query=query,
        category=category, categories=CATEGORIES,
    )


@app.route("/book/<int:book_id>")
def book_detail(book_id):
    book = next((b for b in BOOKS if b["id"] == book_id), None)
    if book is None:
        abort(404)
    return render_template("book.html", book=book)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    # Used only for local testing. On Azure, Gunicorn imports "app" instead.
    app.run(host="127.0.0.1", port=5000, debug=True)
