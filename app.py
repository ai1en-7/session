from flask import Flask, render_template, request, url_for, redirect, session

from library.database import db
from library.config import DB_URI
from library.model import Book

app = Flask(__name__)
app.secret_key = "key-for-exam"
app.config['SQLALCHEMY_DATABASE_URI'] = DB_URI

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    books = db.session.scalars(db.select(Book).order_by(Book.id)).all()
    return render_template('index.html', books=books)

@app.route('/add', methods=['GET', 'POST'])
def add_book():
    if request.method == 'POST':
        try:
            book = Book(
                name=request.form['name'],
                decription=request.form['decription'],
                year=int(request.form['year']),
                cost=int(request.form['cost'])

            )

        except Exception as e:
            return render_template('add_book.html', error=e)

        db.session.add(book)
        db.session.commit()
        return redirect(url_for('index'))

    return render_template('add_book.html')