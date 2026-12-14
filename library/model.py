from library.database import db
from werkzeug.security import generate_password_hash, check_password_hash

class Book(db.Model):
    __table_args__= { "sqlite_autoincrement": True }
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable= False)
    decription = db.Column(db.String(300), nullable=True)
    year = db.Column(db.Integer, nullable=True)
    cost = db.Column(db.Integer, nullable=False)
    genre_id = db.Column(db.Integer, db.ForeignKey('genre.id') ,nullable=True)

    genre = db.relationship("Genre", back_populates="book")


    def update(self, name, decription, year, cost):
        self.name = name
        self.decription = decription
        self.year = year
        self.cost = cost


class User(db.Model):
    __table_args__= { "sqlite_autoincrement": True }
    id = db.Column(db.Integer, primary_key=True)
    login = db.Column(db.String(100), nullable= False)
    password = db.Column(db.String(300), nullable=False)

    def set_password(self, password):
        if len(password)< 8:
            return None
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password, password)

class Genre(db.Model):
    __table_args__= { "sqlite_autoincrement": True }
    id = db.Column(db.Integer, primary_key=True)
    name= db.Column(db.String(200), nullable=False, unique=True)

    book = db.relationship("Book", back_populates="genre")