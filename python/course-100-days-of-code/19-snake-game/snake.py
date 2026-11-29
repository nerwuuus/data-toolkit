class Snake():
    def __init__(self):



    for position in range(0, 3):
        new_segment = Turtle(shape='square')
        new_segment.penup()
        new_segment.color('white')
        new_segment.goto(x_positions[position], y=0)
        segments.append(new_segment)

    x_positions = [0, -20, -40]
    segments = []

    for seg_num in range(len(segments) - 1, 0, -1): # start, stop, step
        new_x = segments[seg_num -1].xcor()
        new_y = segments[seg_num -1].ycor()
        segments[seg_num].goto(new_x, new_y)
    segments[0].forward(20)
