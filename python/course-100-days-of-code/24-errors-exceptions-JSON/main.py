# # with open("a_file.txt") as file:
# #     file.read()

try:
    file = open('a_file.txt')
    a_dictionary = {'key': 'value'}
    print(a_dictionary['asdf'])
except FileNotFoundError:
    file = open('a_file.txt', 'w') # Create a file ('w' - write mode)
    file.write('Something')
except KeyError as error_message:
    print(f'That key {error_message} does not exist.')
else:
    content = file.read()
    print(content)
finally:
    raise TypeError('This is an error that I made up.')


height = float(input("Height: "))
weight = int(input("Weight: "))


if height > 3:
    raise ValueError('Human height should be not over 3 meters.')

bmi = weight / height ** 2
print(bmi)

