import sys

from app import app
from library.database import db
from library.model import Genre
names = sys.argv[1:]

with app.app_context():
    db.create_all()
    for name in names:
        exists = db.session.scalars(
            db.select(Genre).where(Genre.name == name)
        ).first()
        if exists:
            print("Уже существует такая категория")
            continue

        genre = Genre(name = name)
        db.session.add(genre)
    db.session.commit()
