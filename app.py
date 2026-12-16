import os

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from flask_login import (
    LoginManager,
    login_user,
    logout_user,
    login_required,
    current_user
)

from flask_cors import CORS
from extensions import db, login_manager
from models import User, Book
import os
app = Flask(__name__)

# Application configuration

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY", "dev-only-change-me"
)

database_url = os.environ.get("DATABASE_URL", "sqlite:///library.db")

if database_url.startswith("postgres://"):
    database_url = database_url.replace(
        "postgres://", "postgresql://", 1
    )

app.config["SQLALCHEMY_DATABASE_URI"] = database_url"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

CORS(
    app,
    origins=["http://localhost:5173"],
    supports_credentials=True
)

# Initialise extensions
db.init_app(app)
login_manager.init_app(app)


# Load logged-in users
@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


#storyboard data
storyboard = {
    "start":{
        "text": "Welcome to the Library! There are several shelves of books. Which would you like to explore?",
        "choices": {
            "Explore the library": "library",
            "check the shelves": "shelves",
            "Leave the library": "exit",
        }
    },
    "library": {
        "text": "You are in the library. Choose a genre of books.",
        
        "choices": {
            "Fiction": "fiction",
            "Non-fiction": "non-fiction",
            "Poetry": "poetry",
            "Drama": "drama",
            "Fantasy": "fantasy",
            "Mystery": "mystery",
            "Science": "science",
            "Romance": "romance",
            "Adventure": "adventure",
            "Horror": "horror",
            "Back to start": "start"
        }
    },
    
    "shelves": {
        "text": "You are exploring the three floors of the library. What would you like to do?",
        "choices": {
            "Read a book": "book",
            "Return to start": "start"
            }
    },
    "book": {
        "text": "You have selected aa book. You sit down and begin reading. What would you like to do?",
        "choices": {
            "Continue reading": "reading",
            "Choose another book": "library",
            "Return to start": "start"
            }   
    },
    
    "reading": {
        "text": "You become absorbed in the story. You have discovered a new adventure through reading!",
        "choices": {
            "Read another book": "book",
            "Return to library": "library",
            "Return to start": "start"
        }
    },
    
    "fiction": {
        "text": "You enter the fiction section. Here you discover imaginative stories and interesting characters.",

        "choices": {
            "Read a novel": "book",
            "choose another genre": "library",
        }
    },
    
    "non-fiction": {
        "text": "You explore non-fiction books and discover facts about the real world",
        "choices": {
            "Read a book": "book",
            "choose another genre": "library"
        }
    },
    
    "poetry": {
        "text": "You discover beautiful poems filled with emotions and imagination.",
        "choices": {
            "Read a poem": "reading",
            "Choose another genre": "library"
        }
    },
    
    "drama": {
        "text": "You discover dramatic stories about characters, conflicts and performances.",
        "choices": {
            "Read a play": "reading",
            "Choose another genre": "library"
        }
    },

    "fantasy": {
        "text": "You discover magical worlds, dragons, and epic adventures in the fantasy section.",
        "choices": {
            "Start reading": "reading",
            "Choose another genre": "library"
        }
    },
    
    "mystery": {
        "text": "You discover thrilling mysteries, puzzles, and suspenseful stories in the mystery section. Can you solve the mystery?",
        "choices": {
            "Solve the mystery": "reading",
            "Choose another genre": "library"
        }
    },
    
    "science": {
        "text": "You discover books about science, technology and the universe.",
        "choices": {
            "Explore science": "reading",
            "Choose another genre": "library"
        }
    },
    
    "romance": {
        "text": "You discover a collection of romantic stories about relationships.",
        "choices": {
            "Read a book": "reading",
            "Choose another genre": "library"
        }
    },
    
    "adventure": {
        "text": "You discover thrilling and exciting adventures in distant lands.",
        "choices": {
            "Start an advrnture": "reading",
            "Choose another genre": "library"
        }
    },
    
    "horror": {
        "text": "You discover a spooky horror story. Are you brave enough to read it?",
        "choices": {
            "Read the story": "reading",
            "Choose another genre": "library"
        }
    },
    
    "exit": {
        "text": "You have left the library. Thank you for visiting!",
        "choices": {
            "Restart": "start"
        }
    }

}


def validate_storyboard(storyboard):
    errors = []

    for scene_id, scene in storyboard.items():

        if not isinstance(scene, dict):
            errors.append(f"Scene '{scene_id}' is not a dictionary.")
            continue

        if "text" not in scene:
            errors.append(f"Scene '{scene_id}' is missing 'text'.")
            continue

        if "choices" not in scene:
            errors.append(f"Scene '{scene_id}' is missing 'choices'.")
            continue

        if not isinstance(scene["choices"], dict):
            errors.append(
                f"Scene '{scene_id}' choices must be a dictionary."
            )
            continue

        for choice_text, destination in scene["choices"].items():

            if destination not in storyboard:
                errors.append(
                    f"Scene '{scene_id}' has choice '{choice_text}' "
                    f"pointing to missing scene '{destination}'."
                )

    # Check for errors AFTER checking all scenes
    if errors:
        print("\nSTORYBOARD VALIDATION FAILED\n")

        for error in errors:
            print(f"ERROR: {error}")

        raise ValueError(
            f"Storyboard contains {len(errors)} error(s)."
        )

    print("Storyboard validation passed.")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():

    # Redirect users who are already logged in
    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":

        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()

        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        # Check that all fields have been completed
        if not username or not email or not password:
            flash("Please complete all the fields.", "error")
            return render_template("register.html")

        # Check password length
        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "error")
            return render_template("register.html")

        # Check that passwords match
        if password != confirm_password:
            flash("Your passwords do not match.", "error")
            return render_template("register.html")

        # Check if username already exists
        existing_user = db.session.execute(
            db.select(User).filter_by(username=username)
        ).scalar_one_or_none()

        if existing_user:
            flash("This username is already taken.", "error")
            return render_template("register.html")

        # Check if email already exists
        existing_email = db.session.execute(
            db.select(User).filter_by(email=email)
        ).scalar_one_or_none()

        if existing_email:
            flash("This email is already registered.", "error")
            return render_template("register.html")

        # Create a new user
        new_user = User(
            username=username,
            email=email
        )

        # Hash the password
        new_user.set_password(password)

        # Save user to database
        try:
            db.session.add(new_user)
            db.session.commit()

        except Exception:
            db.session.rollback()
            flash("Something went wrong. Please try again.", "error")
            return render_template("register.html")

        flash("Your account has been created successfully!", "success")

        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():

    if current_user.is_authenticated:
        return redirect(url_for("home"))

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        # Find the user by email
        user = db.session.execute(
            db.select(User).filter_by(email=email)
        ).scalar_one_or_none()

        # Check user and password
        if user and user.check_password(password):

            login_user(user)

            flash("Welcome back!", "success")

            return redirect(url_for("books"))

        flash("Incorrect email or password.", "error")

    return render_template("login.html")
# Logout 
@app.route("/logout")
@login_required
def logout():

    logout_user()

    flash("You have successfully logged out.", "success")

    return redirect(url_for("login"))

@app.route("/profile")
@login_required
def profile():

    return render_template("profile.html")

# books catalogue
@app.route("/books")
def books():
    all_books = db.session.execute(
        db.select(Book).order_by(Book.title)
    ).scalars().all()

    return render_template("books.html", books=all_books)


# Add a new book
@app.route("/books/add", methods=["GET", "POST"])
@login_required
def add_book():

    if request.method == "POST":

        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        description = request.form.get("description", "").strip()
        genre = request.form.get("genre", "").strip()
        cover_image = request.form.get("cover_image", "").strip()
        published_year = request.form.get("published_year", "").strip()
        isbn = request.form.get("isbn", "").strip()

        # Check required fields
        if not title or not author or not genre:
            flash("Please complete all required fields.", "error")
            return render_template("add_book.html")

        # Validate publication year
        if published_year:
            try:
                published_year = int(published_year)
            except ValueError:
                flash("Please enter a valid publication year.", "error")
                return render_template("add_book.html")
        else:
            published_year = None

        # Check whether ISBN already exists
        if isbn:
            existing_book = db.session.execute(
                db.select(Book).filter_by(isbn=isbn)
            ).scalar_one_or_none()

            if existing_book:
                flash("This ISBN already exists.", "error")
                return render_template("add_book.html")
        else:
            isbn = None

        # Create the new book
        new_book = Book(
            title=title,
            author=author,
            description=description or None,
            genre=genre,
            cover_image=cover_image or None,
            published_year=published_year,
            isbn=isbn
        )

        try:
            db.session.add(new_book)
            db.session.commit()

            flash("Book added successfully!", "success")
            return redirect(url_for("books"))

        except Exception:
            db.session.rollback()
            flash("Unable to add book. Please try again.", "error")

    return render_template("add_book.html")

@app.route("/api/login", methods=["POST"])
def api_login():

    data = request.get_json() or {}

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    user = db.session.execute(
        db.select(User).filter_by(email=email)
    ).scalar_one_or_none()

    if user and user.check_password(password):

        login_user(user)

        return jsonify({s
            "success": True,
            "message": "Login successful!",
            "username": user.username
        }), 200

    return jsonify({
        "success": False,
        "message": "Incorrect email or password."
    }), 401

@app.route("/scene/<scene_id>")
def get_scene(scene_id):
    scene = storyboard.get(scene_id)

    if scene is None:
        return jsonify({"error": "Scene not found"}), 404

    return jsonify(scene)


validate_storyboard(storyboard)

with app.app_context():
    db.create_all()

    print("Library database created successfully!")


if __name__ == "__main__":
    app.run(debug=True)