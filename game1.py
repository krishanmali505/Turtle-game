import turtle

# Screen
wn = turtle.Screen()
wn.title("Brick Breaker Game")
wn.bgcolor("black")
wn.setup(width=700, height=600)
wn.tracer(0)

# Game control
game_started = False
level_complete = False

# Paddle
paddle = turtle.Turtle()
paddle.shape("square")
paddle.color("white")
paddle.shapesize(stretch_wid=1, stretch_len=6)
paddle.penup()
paddle.goto(0, -250)

# Ball
ball = turtle.Turtle()
ball.shape("circle")
ball.color("red")
ball.penup()
ball.goto(0, 0)

# Speed
base_speed = 0.3
dx = base_speed
dy = base_speed

# Game variables
score = 0
high_score = 0
level = 1

# Blocks
blocks = []
colors = ["red", "orange", "yellow", "green", "blue"]

def create_blocks():
    global blocks
    blocks.clear()

    total_blocks = 15 + (level - 1) * 10

    x = -300
    y = 200

    for i in range(total_blocks):
        block = turtle.Turtle()
        block.shape("square")
        block.color(colors[i % 5])
        block.shapesize(stretch_wid=1, stretch_len=2)
        block.penup()
        block.goto(x, y)
        blocks.append(block)

        x += 80
        if x > 300:
            x = -300
            y -= 40

create_blocks()

# Score display
pen = turtle.Turtle()
pen.hideturtle()
pen.penup()
pen.color("white")

def update_score():
    pen.clear()

    pen.goto(-320, 260)
    pen.write(f"Score: {score}", font=("Arial", 14, "bold"))

    pen.goto(150, 260)
    pen.write(f"High Score: {high_score}", font=("Arial", 14, "bold"))

    pen.goto(-40, 260)
    pen.write(f"Level: {level}", font=("Arial", 14, "bold"))

update_score()

# Start / Restart
def start_game():
    global game_started, dx, dy, score, level, level_complete

    # If level complete → go next level
    if level_complete:
        level_complete = False
    else:
        score = 0
        level = 1

    game_started = True

    # Speed control
    speed = base_speed + (level * 0.05)
    dx = speed
    dy = speed

    ball.goto(0, 0)
    paddle.goto(0, -250)

    pen.clear()
    update_score()

    for block in blocks:
        block.hideturtle()

    create_blocks()

# Controls
def left():
    x = paddle.xcor() - 60
    if x > -320:
        paddle.setx(x)

def right():
    x = paddle.xcor() + 60
    if x < 320:
        paddle.setx(x)

wn.listen()
wn.onkeypress(left, "Left")
wn.onkeypress(right, "Right")
wn.onkeypress(start_game, "space")

# Start message
pen.goto(0, 0)
pen.write("Press SPACE to Start",
          align="center",
          font=("Arial", 16, "bold"))

# Game loop
while True:
    wn.update()

    if game_started:

        # Move ball
        ball.setx(ball.xcor() + dx)
        ball.sety(ball.ycor() + dy)

        # Wall bounce
        if ball.xcor() > 330 or ball.xcor() < -330:
            dx = -dx

        if ball.ycor() > 290:
            dy = -dy

        # Paddle collision
        if (ball.ycor() < -230 and ball.ycor() > -260) and \
           (paddle.xcor() - 100 < ball.xcor() < paddle.xcor() + 100):
            dy = -dy

        # Block collision
        for block in blocks:
            if block.isvisible() and ball.distance(block) < 35:
                block.hideturtle()
                dy = -dy
                score += 10
                update_score()
                break

        # High score
        if score > high_score:
            high_score = score

        # 🎉 LEVEL COMPLETE
        if all(not block.isvisible() for block in blocks):
            game_started = False
            level_complete = True

            dx = 0
            dy = 0

            pen.clear()
            pen.goto(0, 0)
            pen.write(f"LEVEL {level} COMPLETE\nPress SPACE",
                      align="center",
                      font=("Arial", 16, "bold"))

            level += 1

        # ❌ GAME OVER
        if ball.ycor() < -280:
            game_started = False
            dx = 0
            dy = 0

            pen.clear()
            pen.goto(0, 0)
            pen.write("GAME OVER\nPress SPACE to Restart",
                      align="center",
                      font=("Arial", 16, "bold"))

turtle.done()
