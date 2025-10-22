import pandas as pd
from models import Attendance

def export_attendance_csv(db):
    data = Attendance.query.all()
    rows = [{
        'Employee ID': a.employee_id,
        'Date': a.date,
        'Hours Worked': a.hours_worked
    } for a in data]
    df = pd.DataFrame(rows)
    df.to_csv('attendance_report.csv', index=False)

def send_notification(message):
    print(f"[NOTIFICATION]: {message}")
