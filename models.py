from datetime import datetime, timezone

from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from extensions import db


# USER DATABASE MODEL
class User(UserMixin, db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(256),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

    # Create a secure password hash
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    # Check the entered password
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


# BOOK DATABASE MODEL
class Book(db.Model):

    __tablename__ = "books"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(
        db.String(150),
        nullable=False
    )

    author = db.Column(
        db.String(120),
        nullable=False
    )

    description = db.Column(
        db.Text,
        nullable=True
    )

    genre = db.Column(
        db.String(80),
        nullable=False
    )

    cover_image = db.Column(
        db.String(255),
        nullable=True
    )

    published_year = db.Column(
        db.Integer,
        nullable=True
    )

    isbn = db.Column(
        db.String(20),
        unique=True,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc)
    )
