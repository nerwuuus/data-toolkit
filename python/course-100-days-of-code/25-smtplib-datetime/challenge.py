import random
import datetime as dt

now = dt.datetime.now()
day_of_week = now.weekday()

with open("25-smtplib-datetime/quotes.txt", encoding='utf-8') as file:
    quotes = file.readlines()

if day_of_week == 6:
    print(random.choice(quotes).strip())
else:
    print('This is not Sunday!')


