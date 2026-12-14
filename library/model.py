from library.database import db

class Book(db.Model):
    __table_args__= { "sqlite_autoincrement": True }
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable= False)
    decription = db.Column(db.String(300), nullable=True)
    year = db.Column(db.Integer, nullable=True)
    cost = db.Column(db.Integer, nullable=False)


    def update(self, name, decription, year, cost):
        self.name = name
        self.decription = decription
        self.year = year
        self.cost = cost

    