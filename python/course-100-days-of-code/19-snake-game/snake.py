class Snake():
    def __init__(self):
        self.segments = []
        self.x_positions = [0, -20, -40]
        
    def add_snake(self):
        for position in range(0, 3):
            new_segment = Turtle(shape='square')
            new_segment.penup()
            new_segment.color('white')
            new_segment.goto(self.x_positions[position], y=0)
            self.segments.append(new_segment)

    def move_snake(self):
        for seg_num in range(len(self.segments) - 1, 0, -1): # start, stop, step
            new_x = self.segments[seg_num -1].xcor()
            new_y = self.segments[seg_num -1].ycor()
            self.segments[seg_num].goto(new_x, new_y)
        self.segments[0].forward(20)
