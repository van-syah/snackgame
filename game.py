import turtle
import time

delay = 0.1

wn = turtle.Screen()
wn.title("game")
wn.bgcolor("blue")
wn.setup(width=600, height=600)
wn.tracer(0) 

# Kepaala Uler
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("Red")
head.penup()
head.goto(0,0)
head.direction = "stop"

# Functions arah
def go_up():
    if head.direction != "down":  
        head.direction = "up"

def go_down():
    if head.direction != "up":
        head.direction = "down"

def go_left():
    if head.direction != "right":
        head.direction = "left"

def go_right():
    if head.direction != "left":
        head.direction = "right"

# Function gerak
def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)

    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)

    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)

    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# Keyboard binding 
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

# Main Loop
while True:
    wn.update()
    move()
    time.sleep(delay)

wn.mainloop()
