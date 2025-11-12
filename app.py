from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)

# -----------------------------
# Database Configuration
# -----------------------------
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(BASE_DIR, "instance", "firstapp.db")
os.makedirs(os.path.join(BASE_DIR, "instance"), exist_ok=True)
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# -----------------------------
# Database Model
# -----------------------------
class Person(db.Model):
    sno        = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(120), nullable=False)
    last_name  = db.Column(db.String(120))
    email      = db.Column(db.String(200))
    city       = db.Column(db.String(120))

with app.app_context():
    db.create_all()

# -----------------------------
# ROUTE 1: Home (Display + Add)
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name  = request.form["last_name"]
        email      = request.form["email"]
        city       = request.form["city"]

        # Create and save new record
        record = Person(first_name=first_name, last_name=last_name,
                        email=email, city=city)
        db.session.add(record)
        db.session.commit()

        return redirect(url_for("index"))

    # Display all records
    people = Person.query.all()
    return render_template("index.html", people=people)

# -----------------------------
# ROUTE 2: Delete Record
# -----------------------------
@app.route("/delete/<int:sno>")
def delete_person(sno):
    person = Person.query.get_or_404(sno)
    db.session.delete(person)
    db.session.commit()
    return redirect(url_for("index"))

# -----------------------------
# ROUTE 3: Update Record
# -----------------------------
@app.route("/update/<int:sno>", methods=["GET", "POST"])
def update_person(sno):
    person = Person.query.get_or_404(sno)
    if request.method == "POST":
        person.first_name = request.form["first_name"]
        person.last_name  = request.form["last_name"]
        person.email      = request.form["email"]
        person.city       = request.form["city"]

        db.session.commit()
        return redirect(url_for("index"))
    
    # When GET request → show the update page
    return render_template("update.html", person=person)

# -----------------------------
# Run the app
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
