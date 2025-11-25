import turtle

def koch_curve(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        for angle in [60, -120, 60, 0]:
            koch_curve(t, order - 1, size / 3)
            t.left(angle)

def draw_koch_snowflake(order, size=300):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.speed(0)  
    t.penup()
    t.goto(-size / 2, size / 3)
    t.pendown()

    for _ in range(3):
        koch_curve(t, order, size)
        t.right(120)

    window.mainloop()


try:
    order = int(input("Enter the order of the Koch snowflake (recommended 0-5): "))
    if order > 6:
        print("The level is too high, drawing will take a long time. Level 6 set.")
        order = 6

    draw_koch_snowflake(order)  

except ValueError:
    print(f"Please enter an integer.")