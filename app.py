from flask import Flask
from models import db
from flask_sqlalchemy import SQLAlchemy
import os

app =Flask(__name__)

basedir = os.path.abspath(os.path.dirname(__file__))
db_path = os.path.join(basedir, 'instance', 'app.db')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + db_path
app.config['SECRET_KEY'] = "secret" 

db.init_app(app)

with app.app_context():
    db.create_all()
    

from flask import Flask, render_template, redirect, url_for
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
from models import db, User, Employee, Resource, Project, Attendance
from forms import LoginForm, EmployeeForm, ResourceForm, ProjectForm, AttendanceForm
from utils import export_attendance_csv, send_notification

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.before_request
def create_tables():
    if not hasattr(app, "_tables_created"):
        db.create_all()
        if not User.query.first():
            admin = User(username="admin", password=generate_password_hash("admin"), role="admin")
            db.session.add(admin)
            db.session.commit()
        app._tables_created = True


@app.route("/", methods=["GET","POST"])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and check_password_hash(user.password, form.password.data):
            login_user(user)
            return redirect(url_for("dashboard"))
    return render_template("login.html", form=form)

@app.route("/dashboard")
@login_required
def dashboard():
    employees = Employee.query.count()
    resources = Resource.query.count()
    projects = Project.query.count()
    attendance = Attendance.query.count()
    return render_template("dashboard.html", employees=employees, resources=resources, projects=projects, attendance=attendance)

@app.route("/employees", methods=["GET","POST"])
@login_required
def manage_employees():
    form = EmployeeForm()
    if form.validate_on_submit():
        emp = Employee(name=form.name.data, skills=form.skills.data)
        db.session.add(emp)
        db.session.commit()
    employees = Employee.query.all()
    return render_template("employees.html", form=form, employees=employees)

@app.route("/resources", methods=["GET","POST"])
@login_required
def manage_resources():
    form = ResourceForm()
    if form.validate_on_submit():
        res = Resource(name=form.name.data, type=form.type.data, status=form.status.data)
        db.session.add(res)
        db.session.commit()
    resources = Resource.query.all()
    return render_template("resources.html", form=form, resources=resources)

@app.route("/projects", methods=["GET","POST"])
@login_required
def manage_projects():
    form = ProjectForm()
    if form.validate_on_submit():
        proj = Project(name=form.name.data, deadline=form.deadline.data, client=form.client.data)
        db.session.add(proj)
        db.session.commit()
    projects = Project.query.all()
    return render_template("projects.html", form=form, projects=projects)

@app.route("/attendance", methods=["GET","POST"])
@login_required
def attendance():
    form = AttendanceForm()
    if form.validate_on_submit():
        record = Attendance(employee_id=form.employee_id.data, hours_worked=form.hours_worked.data, date=datetime.utcnow())
        db.session.add(record)
        db.session.commit()
    logs = Attendance.query.all()
    return render_template("attendance.html", form=form, logs=logs)

@app.route("/export")
@login_required
def export():
    export_attendance_csv(db)
    send_notification("Attendance report exported successfully!")
    return redirect(url_for("dashboard"))

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for("login"))

with app.app_context():
    db.create_all()
    if not User.query.first():
        admin = User(username="admin", password=generate_password_hash("admin"), role="admin")
        db.session.add(admin)
        db.session.commit()


if __name__ == "__main__":
    app.run(debug=True)
