from turtle import Turtle, Screen
import random

screen = Screen()
screen.setup(width=500, height=400)
choice = screen.textinput(title='Make your choice', prompt='Which turtle will win the race? Enter a color: ')
colors = ['red', 'orange', 'blue', 'green', 'purple', 'yellow']
y_positions = [-70, -40, -10, 20, 50, 80]
all_turtles = []

for turtle_index in range(0, 6):
    turtle = Turtle(shape='turtle')
    turtle.penup()
    turtle.goto(x=-240, y=y_positions[turtle_index])
    turtle.color(colors[turtle_index])
    all_turtles.append(turtle)

if choice:
    race_on = True

while race_on:

    for turtle in all_turtles:
        if turtle.xcor() > 230:
            race_on = False
            winning_color = turtle.pencolor()
            if winning_color == choice:
                print(f"You've won! The {winning_color} turtle is the winner!")
            else:
                print(f"You've lost! The {winning_color} turtle is the winner!")

        move_distance = random.randint(0, 40)
        turtle.forward(move_distance)

screen.exitonclick()
