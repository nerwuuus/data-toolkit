import random
import datetime as dt
import csv
import pandas as pd


# 1. Update the birthdays.csv
data = [
    {'name': 'Mum', 'email': 'placeholder@email.com', 'year': '1966', 'month': '11', 'day': '12'},
    {'name': 'Dad', 'email': 'placeholder2@email.com', 'year': '1967', 'month': '06', 'day': '06'}
]

with open("25-smtplib-datetime/birthday-wisher-extrahard/birthdays.csv", 'w', newline='') as csv_file:
    fieldnames = ['name', 'email', 'year', 'month', 'day']
    csv_writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
    csv_writer.writeheader()
    csv_writer.writerows(data)


# 2. Check if today matches a birthday in the birthdays.csv
now = dt.datetime.now()

birthdays = pd.read_csv("25-smtplib-datetime/birthday-wisher-extrahard/birthdays.csv")

 

birthday_people = birthdays[
    (birthdays['day'] == now.day) & 
    (birthdays['month'] == now.month)
    ]


# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv
# if not birthday_people.empty(): 



# 4. Send the letter generated in step 3 to that person's email address.




