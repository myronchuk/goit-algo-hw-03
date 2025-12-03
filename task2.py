from __future__ import annotations

import turtle


def koch_segment(length: float, order: int) -> None:
    """Draw one Koch curve segment of given order."""
    if order == 0:
        turtle.forward(length)
        return

    length /= 3.0
    koch_segment(length, order - 1)
    turtle.left(60)
    koch_segment(length, order - 1)
    turtle.right(120)
    koch_segment(length, order - 1)
    turtle.left(60)
    koch_segment(length, order - 1)

def draw_koch_snowflake(length: float, order: int) -> None:
    """Draw a full Koch snowflake of given order."""
    for _ in range(3):
        koch_segment(length, order)
        turtle.right(120)


def main() -> None:
    level_str = input("Enter recursion level (e.g. 0–5): ").strip()
    try:
        level = int(level_str)
        if level < 0:
            raise ValueError
    except ValueError:
        print("Invalid recursion level.")
        return

    turtle.speed("fastest")
    turtle.penup()
    turtle.goto(-150, 50)
    turtle.pendown()

    draw_koch_snowflake(300, level)

    turtle.hideturtle()
    turtle.done()


if __name__ == "__main__":
    main()
