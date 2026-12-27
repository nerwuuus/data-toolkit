import datetime as dt

# Display the current datetime
now = dt.datetime.now()
# Display the current year
year = now.year
print(year)

if year > 2020:
    print('Test')

month = now.month
print(month)

day_of_week = now.weekday()
print(day_of_week)


date_of_birth = dt.datetime(
    year=1990, 
    month=1, 
    day=10, 
    hour=4
    )
print(date_of_birth)
