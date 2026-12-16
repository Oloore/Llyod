
from app import app
from extensions import db
from models import Book

sample_books = [
    {
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien",
        "description": "A hobbit named Bilbo Baggins goes on an unexpected adventure.",
        "genre": "Fantasy",
        "published_year": 1937,
        "cover_image": ""
    },
    {
        "title": "Pride and Prejudice",
        "author": "Jane Austen",
        "description": "A classic novel about love, family and social expectations.",
        "genre": "Romance",
        "published_year": 1813,
        "cover_image": ""
    },
    {
        "title": "Harry Potter and the Philosopher's Stone",
        "author": "J.K. Rowling",
        "description": "A young boy discovers that he is a wizard and begins his magical education.",
        "genre": "Fantasy",
        "published_year": 1997,
        "cover_image": ""
    },
    {
        "title": "The Hunger Games",
        "author": "Suzanne Collins",
        "description": "Katniss Everdeen enters a dangerous televised competition.",
        "genre": "Adventure",
        "published_year": 2008,
        "cover_image": ""
    },
    {
        "title": "The Silent Patient",
        "author": "Alex Michaelides",
        "description": "A psychological thriller about a woman who stops speaking after a shocking incident.",
        "genre": "Mystery",
        "published_year": 2019,
        "cover_image": ""
    }
]

with app.app_context():
    added_count = 0

    for book_data in sample_books:
        existing_book = db.session.execute(
            db.select(Book).filter_by(title=book_data["title"])
        ).scalar_one_or_none()

        if existing_book is None:
            new_book = Book(**book_data)
            db.session.add(new_book)
            added_count += 1

    db.session.commit()

    print(f"{added_count} new books added successfully!")
