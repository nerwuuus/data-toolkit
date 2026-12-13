numbers = [1, 2, 3]
new_numbers = [n + 1 for n in numbers]
print(new_numbers)

name = 'Patryk'
new_list = [letter for letter in name]
print(new_list)

multiplied_numbers = [number * 2 for number in range(1, 5)]
print(multiplied_numbers)


# Conditional list comprehension
names = ['Alex', 'Beth', 'Caroline', 'Dave', 'Eleanor', 'Freddie']
short_names = [name.upper() for name in names if len(name) > 5]
print(short_names)

list_of_strings = ['9', '0', '32', '8', '2', '8', '64', '29', '42', '99']
numbers = [int(n) for n in list_of_strings]
result = [number for number in numbers if number % 2 == 0]
print(result)



# Dictionary comprehension
import random
names_dict = ['Alex', 'Beth', 'Caroline', 'Dave', 'Eleanor', 'Freddie']
students_scores = {student:random.randint(0, 100) for student in names_dict} 
print(students_scores)

passed_students = {student:score for (student, score) in students_scores.items() if score >= 60}
print(passed_students)



sentence = "What is the Airspeed Velocity of an Unladen Swallow?"
result = {i:len(i) for i in sentence.split()}
print(result)


weather_c = {"Monday": 12, "Tuesday": 14, "Wednesday": 15, "Thursday": 14, "Friday": 21, "Saturday": 22, "Sunday": 24}
weather_f = {weekday:((temp_c * 9/5) + 32) for (weekday, temp_c) in weather_c.items()}
print(weather_f)
