import turtle

def pythagoras_tree(t, branch_length, level):

    # Base case
    if level == 0:
        return

    # Draw branch
    t.forward(branch_length)

    # Left branch
    t.left(45)
    pythagoras_tree(t, branch_length * 0.7, level - 1)

    # Right branch
    t.right(90)
    pythagoras_tree(t, branch_length * 0.7, level - 1)

    # Return to original angle
    t.left(45)

    # Return to previous position
    t.backward(branch_length)


def draw_tree(level, size=100):

    screen = turtle.Screen()
    screen.bgcolor("white")
    screen.title("Pythagoras Tree")

    # Faster drawing
    screen.tracer(0)

    t = turtle.Turtle()
    t.speed(0)

    # Start position
    t.left(90)

    t.penup()
    t.goto(0, -250)
    t.pendown()

    # Draw tree
    pythagoras_tree(t, size, level)

    screen.update()
    turtle.done()


def main():

    try:
        level = int(input("Enter recursion level (1-10): "))

        if level < 0:
            print("Recursion level must be non-negative.")
            return

        if level > 10:
            print("Please choose a level between 0 and 10.")
            return

        draw_tree(level)

    except ValueError:
        print("Please enter a valid integer.")


if __name__ == "__main__":
    main()