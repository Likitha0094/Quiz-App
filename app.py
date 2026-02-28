from flask import Flask, render_template, request, url_for,redirect,flash,session
from datastructure import engine,User
from sqlalchemy.orm import sessionmaker
from werkzeug.security import generate_password_hash,check_password_hash
from python_quiz import python_questions, java_questions, aptitude_questions, grammar_questions
from config import secret_key


app = Flask(__name__)
app.secret_key = secret_key


Session = sessionmaker(bind = engine)
def get_db():
    return Session()







@app.route("/")
def index():
    return render_template("home.html")


@app.route("/home",methods = ["GET","POST"])
def home():


    return render_template("home.html")


@app.route("/register",methods= ["GET","POST"])
def register():
    
    if request.method == "POST":
        
        name = request.form.get("name")
        email = request.form.get("email")
        password = request.form.get("password")

        hashed_password = generate_password_hash(password)

        db = get_db()   # create session

        user = User(name=name, email=email, password=hashed_password)

        db.add(user)
        db.commit()
        db.close()

        flash("registered successfully please login")

        return redirect(url_for("login"))
        
    return render_template("register.html")

@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        db = get_db()
        user = db.query(User).filter_by(email=email).first()
        db.close()

        session.clear()

        if user and check_password_hash(user.password, password):

            session["user_id"] = user.id
            session["user_email"] = user.email

            return redirect(url_for("dashboard"))

        else:
            flash("Invalid email or password")

    return render_template("login.html")

@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect(url_for("login"))

    return render_template("dashboard.html")



def get_questions(subject):

    if subject == "python":
        return python_questions

    elif subject == "java":
        return java_questions

    elif subject == "aptitude":
        return aptitude_questions

    elif subject == "grammar":   # fix spelling
        return grammar_questions

    else:
        return []
    

@app.route("/quiz/<subject>")
def quiz(subject):

    if "user_id" not in session:
        return redirect(url_for("login"))

    questions = get_questions(subject)

    return render_template(
        "quiz.html",
        questions=questions,
        subject=subject
    )

@app.route("/result/<subject>", methods=["POST"])
def result(subject):

    if "user_id" not in session:
        return redirect(url_for("login"))

    questions = get_questions(subject)

    score = 0

    for q in questions:

        selected = request.form.get(str(q.q_id))

        if selected and int(selected) == q.correctOption:
            score += 1

    total = len(questions)

    return render_template(
        "result.html",
        score=score,
        total=total,
        subject=subject
    )
@app.route("/logout")
def logout():

    session.clear()

    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)