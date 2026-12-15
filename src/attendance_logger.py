import time
from datetime import date
import csv

time_now = time.strftime('%H:%M:%S')
today = str(date.today())
print (today)
shift = {'employee_ID': '20000103','date': '2026-12-15', 'start-time': '07:00', 'end_time': '16:30'}
log = {'employee_ID': '','date': '', 'time': ''}

print(f"Current Time: {time_now}")

employee_ID = input('Input your employee_ID')

if shift['employee_ID'] == employee_ID and today == shift['date']:
    log["employee_ID"] = employee_ID
    log["date"] = today
    log["time"] = time_now

    with open("data/attendance_logs.csv", mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(log.values())
