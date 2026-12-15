import csv
from datetime import date
from pathlib import Path

today = str(date.today())
file_path = Path("data/{today}_attendance_logs.csv") / "data.csv"

if file_path.is_file():
    print ("Use current file")
else:
    header= ['employee_ID', 'date', 'time']
    file_path = rf"data/{today}_attendance_logs.csv"
    with open(file_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(header)