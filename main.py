import turtle
import random

drawing_board = turtle.Screen()
drawing_board.bgcolor("light blue")
drawing_board.title("Catch The Turtle")
drawing_board.setup(width=500, height=500)

turtle_instance = turtle.Turtle()
turtle_instance.shape("turtle")
turtle_instance.color("dark green")
turtle_instance.shapesize(2, 2)
turtle_instance.penup()
turtle_instance.speed(0)

panel = turtle.Turtle()
panel.hideturtle()
panel.penup()
panel.goto(0, 260)

message_Box = turtle.Turtle()
message_Box.hideturtle()
message_Box.penup()
message_Box.goto(0, 0)

score = 0
time = 20
over = False
speed_ms = 1100
side = 60

def write_panel(text):
    panel.clear()
    panel.write(text, align="center", font=("Arial", 16, "bold"))


def panel_update():
    write_panel(f"Time: {time} | Score: {score}")


def rand_pos():
    w = (drawing_board.window_width() // 2) - side
    h = (drawing_board.window_height() // 2) - side - 60

    max_x = min(w, 350)
    max_y = min(h, 200)
    min_x = max(-w, -350)
    min_y = max(-h, -200)

    x = random.randint(min_x, max_x)
    y = random.randint(min_y, max_y)

    return x, y


def jump():
    if over:
        return
    x, y = rand_pos()
    turtle_instance.setheading(random.randint(0, 359))
    turtle_instance.goto(x, y)

    current_speed = max(speed_ms - (score * 50), 500)
    drawing_board.ontimer(jump, current_speed)

def hit(x, y):
    global score, speed_ms
    if over:
        return
    score += 1
    panel_update()

    turtle_instance.onclick(None)
    turtle_instance.goto(rand_pos())
    turtle_instance.onclick(hit)

def tick():
    global time, over
    if over:
        return
    if time > 0:
        panel_update()
        time -= 1
        drawing_board.ontimer(tick, 1000)
    else:
        over = True
        turtle_instance.onclick(None)
        message_Box.clear()
        message_Box.write(f"Time Over!\nScore: {score}",
                          align="center", font=("Arial", 24, "bold"))
        message_Box.goto(0, -50)
        message_Box.write("Press SPACE to restart",
                          align="center", font=("Arial", 14, "normal"))


def start():
    global score, time, over, speed_ms
    score = 0
    time = 20
    over = False
    speed_ms = 1100
    panel_update()
    message_Box.clear()

    turtle_instance.goto(rand_pos())
    turtle_instance.onclick(hit)
    jump()
    tick()


message_Box.write("Catch the Turtle!\nPress SPACE to start",
                  align="center", font=("Arial", 18, "bold"))

drawing_board.onkey(start, "space")
drawing_board.listen()
turtle.mainloop()

