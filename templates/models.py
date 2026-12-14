from flask_sqlalchemy import SQLAlchemy
import datetime
from flask_moment import Moment
from flask_migrate import Migrate

db = SQLAlchemy()


class URLmodal(db.Model):
    __tablename__ = "url_modal"

    id = db.Column(db.Integer, primary_key=True)
    site_url = db.Column(db.String(500), nullable=False)
    site_name = db.Column(db.String(200), nullable=False)
    logo_url = db.Column(db.String(500), nullable=True)


class NOTEmodal(db.Model):
    __tablename__ = "note_modal"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(90), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime,default=datetime.datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.datetime.utcnow,
        onupdate=datetime.datetime.utcnow
        )