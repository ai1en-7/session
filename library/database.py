from flask_sqlalchemy import SQLAlchemy
import sqlalchemy as sa

db = SQLAlchemy()

@sa.event.listens_for(sa.engine.Engine, 'connect')
def enable_foreign_keys(dbapi_connection, connection_record):
    dbapi_connection.execute('PRAGMA foreign_keys=ON')