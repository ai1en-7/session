from flask import Flask, render_template, request, url_for, redirect, session

from library.database import db
from library.config import DB_URI
from library.model import Book, User, Genre
from library.decorators import login_req, guest

app = Flask(__name__)
app.secret_key = "key-for-exam"
app.config['SQLALCHEMY_DATABASE_URI'] = DB_URI

db.init_app(app)

with app.app_context():
    db.create_all()

def all_genres():
    genres = db.session.scalars(db.select(Genre).order_by(Genre.name)).all()
    return genres

def genre_form():
    gen = request.form.get('genre_id')
    return int(gen)

@app.context_processor
def inject_current_user():
    user_id = session.get('user_id')
    user = db.session.get(User, user_id) if user_id else None
    return {'current_user': user, 'genres': all_genres()}

@app.route('/')
def index():
    books = db.session.scalars(db.select(Book).order_by(Book.id)).all()
    return render_template('index.html', books=books)

@app.route("/genre/<int:genre_id>")
def book_genres(genre_id):
    genre = db.get_or_404(Genre, genre_id)
    return render_template('genre.html', genre = genre)

@app.route('/add_book', methods=['GET', 'POST'])
@login_req
def add_book():
    if request.method == 'POST':
        try:
            book = Book(
                name=request.form['name'],
                decription=request.form['decription'],
                year=int(request.form['year']),
                cost=int(request.form['cost'])

            )
            book.genre_id= genre_form()
        except Exception as e:
            return render_template('add_book.html', error=e)
        db.session.add(book)
        db.session.commit()
        return redirect(url_for('index'))

    return render_template('add_book.html')

@app.route('/book/<int:book_id>/delete', methods=['GET'])
@login_req
def delete_book(book_id):
    book = db.get_or_404(Book, book_id)
    db.session.delete(book)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/book/<int:book_id>/change_book', methods=['GET', 'POST'])
@login_req
def change_book(book_id):
    book = db.get_or_404(Book, book_id)
    if request.method == 'POST':
        try:
            book.update(
                name=request.form['name'],
                decription=request.form['decription'],
                year=int(request.form['year']),
                cost=int(request.form['cost'])
            )
        except Exception as e:
            return render_template('change.html', error=e)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('change.html', book=book)

@app.route('/register', methods=['POST', 'GET'])
@guest
def register():
    if request.method == 'POST':
        login = request.form['login']
        password = request.form['password']
        password2 = request.form['password2']

        if password != password2:
            return render_template('register.html', error='Введите правильный пароль')
        exist = db.session.scalar(
            db.select(User).where(User.login == login)
        )
        if exist:
            return render_template('register.html', error='Логин занят')
        user = User(login=login)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['POST', 'GET'])
@guest
def login():
    if request.method == 'POST':
        login = request.form['login']
        password = request.form['password']

        user = db.session.scalar(
            db.select(User).where(User.login == login)
        )
        if user is None or not user.check_password(password):
            return render_template('login.html', error = 'Введите правильный логин и пароль')
        session['user_id'] = user.id
        return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/logout', methods= ['POST', 'GET'])
def logout():
    session.clear()
    return redirect(url_for('index'))