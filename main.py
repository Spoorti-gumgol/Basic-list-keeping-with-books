from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column
from sqlalchemy import Integer,String,Float


class Base(DeclarativeBase):
    pass
'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''

db = SQLAlchemy(model_class=Base)

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///books.db"
db.init_app(app)

class Book(db.Model):
    id:Mapped[int] = mapped_column(Integer,primary_key=True)
    title:Mapped[str] = mapped_column(String(250),unique=False,nullable=False)
    author:Mapped[str] = mapped_column(String(250),unique=True,nullable=False)
    rating:Mapped[int] = mapped_column(Integer,unique=False,nullable=False)


with app.app_context():
    db.create_all()

@app.route('/')
def home():
    with app.app_context():
        result = db.session.execute(db.select(Book).order_by(Book.title))
        all_books = result.scalars().all()
        return render_template('index.html',book= all_books)


@app.route("/add",methods=['POST','GET'])
def add():
    if request.method == "POST":
        new_book = Book(
            title = request.form["title"],
            author = request.form["author"],
            rating = request.form["rating"]
        )
        db.session.add(new_book)
        db.session.commit()
        return redirect(url_for("home"))

    
    return render_template('add.html')

@app.route("/edit/<int:id>",methods=["POST","GET"])
def edit_rating(id):
    #id = request.form.get('id',type=int)
    result = db.get_or_404(Book, id)
    if request.method == "POST":
        result.rating = int(request.form['new_rating'])
        db.session.commit()
        return redirect(url_for("home"))
    
    return render_template("edit_rating.html",book = result)

@app.route("/delete/<int:id>",methods=["POST","GET"])
def delete(id):
    result = db.get_or_404(Book,id)
    db.session.delete(result)
    db.session.commit()
    return redirect(url_for("home"))



if __name__ == "__main__":
    app.run(debug=True)

