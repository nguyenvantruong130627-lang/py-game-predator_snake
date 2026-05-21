import turtle
import time
import random

# Tốc độ game (thời gian delay giữa các vòng lặp)
delay = 0.1

# Điểm số
score = 0
high_score = 0

# 1. Khởi tạo màn hình game
wn = turtle.Screen()
wn.title("Game Rắn Săn Mồi bằng Python")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)

# 2. Tạo đầu con rắn
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("green")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# 3. Tạo thức ăn
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

segments = []

# Tạo bảng điểm
pen = turtle.Turtle()
pen.speed(0)
pen.shape("square")
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Điểm: 0  Kỷ lục: 0", align="center", font=("Candara", 24, "bold"))

# 4. Các hàm điều khiển hướng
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

# Kết nối bàn phím
wn.listen()
wn.onkeypress(go_up, "Up")
wn.onkeypress(go_down, "Down")
wn.onkeypress(go_left, "Left")
wn.onkeypress(go_right, "Right")

# 5. Vòng lặp game chính
while True:
    wn.update()

    # Kiểm tra va chạm với tường
    if head.xcor() > 290 or head.xcor() < -290 or head.ycor() > 290 or head.ycor() < -290:
        time.sleep(1)
        head.goto(0, 0)
        head.direction = "stop"

        # Giấu các đoạn thân cũ
        for segment in segments:
            segment.goto(1000, 1000)
        segments.clear()

        # Reset điểm số về 0 khi thua
        score = 0
        pen.clear()
        pen.write(f"Điểm: {score}  Kỷ lục: {high_score}", align="center", font=("Candara", 24, "bold"))

    # Kiểm tra ăn thức ăn
    if head.distance(food) < 20:
        x = random.randint(-280, 280)
        y = random.randint(-280, 280)
        food.goto(x, y)

        # Thêm đoạn thân mới
        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segments.append(new_segment)

        # Tăng điểm số
        score += 10
        if score > high_score:
            high_score = score
        
        pen.clear()
        pen.write(f"Điểm: {score}  Kỷ lục: {high_score}", align="center", font=("Candara", 24, "bold"))

    # Di chuyển các đoạn thân theo thứ tự ngược
    for index in range(len(segments) - 1, 0, -1):
        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()
        segments[index].goto(x, y)

    # Đoạn thân đầu tiên đến vị trí cũ của đầu
    if len(segments) > 0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x, y)

    move()

    # Kiểm tra va chạm đầu với thân
    for segment in segments:
        if segment.distance(head) < 20:
            time.sleep(1)
            head.goto(0, 0)
            head.direction = "stop"

            for seg in segments:
                seg.goto(1000, 1000)
            segments.clear()

            score = 0
            pen.clear()
            pen.write(f"Điểm: {score}  Kỷ lục: {high_score}", align="center", font=("Candara", 24, "bold"))

    time.sleep(delay)

    