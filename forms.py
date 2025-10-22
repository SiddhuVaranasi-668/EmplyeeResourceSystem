from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, FloatField, DateField
from wtforms.validators import DataRequired

class LoginForm(FlaskForm):
    username = StringField("Username", validators=[DataRequired()])
    password = PasswordField("Password", validators=[DataRequired()])
    submit = SubmitField("Login")

class EmployeeForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    skills = StringField("Skills")
    submit = SubmitField("Save")

class ResourceForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    type = StringField("Type")
    status = SelectField("Status", choices=[('available', 'Available'), ('assigned', 'Assigned')])
    submit = SubmitField("Save")

class ProjectForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired()])
    deadline = DateField("Deadline", validators=[DataRequired()])
    client = StringField("Client")
    submit = SubmitField("Save")

class AttendanceForm(FlaskForm):
    employee_id = StringField("Employee ID")
    hours_worked = FloatField("Hours Worked")
    submit = SubmitField("Mark Attendance")
