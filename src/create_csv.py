import csv
from datetime import date

today = str(date.today())

header= ['employee_ID', 'date', 'time']
file_path = rf"data/{today}_attendance_logs.csv"
with open(file_path, mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(header)