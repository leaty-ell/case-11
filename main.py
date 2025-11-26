# Part of case-study #11
#Developers: Ponasenko.E, Limanova.E, Smorodina.A, Nazarenko.V
#

import turtle
import math
from typing import Tuple, List
import ru_local as ru


def setup_turtle() -> None:
    """
    Set up turtle graphics with default settings.
    
    Returns:
        None
    """
    turtle.speed(0)
    turtle.hideturtle()
    turtle.bgcolor("white")
    turtle.pensize(1)
    turtle.colormode(255)



def clear_screen() -> None:
    """
    Clear the turtle screen and reset position.
    
    Returns:
        None
    """
    turtle.clearscreen()
    setup_turtle()



def koch_curve(order: int, size: float) -> None:
    """
    Draw Koch curve fractal.
    
    Args:
        order: Recursion depth
        size: Segment length
    
    Returns:
        None
    """
    if order == 0:
        turtle.forward(size)
    else:
        koch_curve(order - 1, size / 3)
        turtle.left(60)
        koch_curve(order - 1, size / 3)
        turtle.right(120)
        koch_curve(order - 1, size / 3)
        turtle.left(60)
        koch_curve(order - 1, size / 3)


def koch_snowflake(order: int, size: float) -> None:
    """
    Draw Koch snowflake (three Koch curves).
    
    Args:
        order: Recursion depth
        size: Segment length
    
    Returns:
        None
    """
    for _ in range(3):
        koch_curve(order, size)
        turtle.right(120)


def draw_koch_snowflake(level: int, size: int) -> None:
    """
    Draw complete Koch snowflake.
    
    Args:
        level: Recursion level
        size: Snowflake size
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(-size / 2, size / 3)
    turtle.pendown()
    koch_snowflake(level, size)


def draw_koch_curve(level: int, size: int) -> None:
    """
    Draw single Koch curve.
    
    Args:
        level: Recursion level
        size: Curve length
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(-size / 2, 0)
    turtle.pendown()
    koch_curve(level, size)



def count_levy_segments(level: int) -> int:
    """
    Count total segments for Levy curve.
    
    Args:
        level: Recursion level
    
    Returns:
        Total number of segments
    """
    if level == 0:
        return 1
    return 2 * count_levy_segments(level - 1) + 1


def color_by_progress(current: int, total: int) -> Tuple[int, int, int]:
    """
    Generate color based on drawing progress.
    
    Args:
        current: Current segment
        total: Total segments
    
    Returns:
        RGB color tuple
    """
    t = current / total if total > 0 else 0
    
    if t < 0.25:
        r = int(150 - 50 * (t / 0.25))
        g = int(50 * (t / 0.25))
        b = int(200 + 55 * (t / 0.25))
    elif t < 0.5:
        r = int(100 + 50 * ((t - 0.25) / 0.25))
        g = int(50 + 100 * ((t - 0.25) / 0.25))
        b = 255
    elif t < 0.75:
        r = int(150 - 100 * ((t - 0.5) / 0.25))
        g = int(150 + 105 * ((t - 0.5) / 0.25))
        b = int(255 - 100 * ((t - 0.5) / 0.25))
    else:
        r = int(50 + 205 * ((t - 0.75) / 0.25))
        g = 255
        b = int(155 - 155 * ((t - 0.75) / 0.25))
    
    return (r, g, b)


def levy_curve(length: float, level: int, progress: List[int], total_segments: int) -> None:
    """
    Draw Levy curve with color gradient.
    
    Args:
        length: Segment length
        level: Recursion level
        progress: Progress counter
        total_segments: Total segments count
    
    Returns:
        None
    """
    if level == 0:
        turtle.pencolor(color_by_progress(progress[0], total_segments))
        turtle.forward(length)
        progress[0] += 1
    else:
        turtle.left(45)
        levy_curve(length, level - 1, progress, total_segments)
        turtle.right(90)
        levy_curve(length, level - 1, progress, total_segments)
        turtle.left(45)


def draw_levy_curve(level: int, size: int) -> None:
    """
    Draw complete Levy curve.
    
    Args:
        level: Recursion level
        size: Base segment length
    
    Returns:
        None
    """
    clear_screen()
    total_segments = count_levy_segments(level)
    progress = [0]
    
    print(f"Total segments: {total_segments}")
    
    turtle.penup()
    turtle.goto(-100, -100)
    turtle.pendown()
    
    levy_curve(size, level, progress, total_segments)



def ice_fractal_1(order: int, size: float) -> None:
    """
    Draw first version of ice fractal.
    
    Args:
        order: Recursion depth
        size: Segment length
    
    Returns:
        None
    """
    if order == 0:
        turtle.forward(size)
    else:
        ice_fractal_1(order - 1, size / 2)
        turtle.left(90)
        ice_fractal_1(order - 1, size / 4)
        turtle.left(180)
        ice_fractal_1(order - 1, size / 4)
        turtle.left(90)
        ice_fractal_1(order - 1, size / 2)


def ice_fractal_1_mirror(order: int, size: float) -> None:
    """
    Draw mirrored version of first ice fractal.
    
    Args:
        order: Recursion depth
        size: Segment length
    
    Returns:
        None
    """
    if order == 0:
        turtle.forward(size)
    else:
        ice_fractal_1_mirror(order - 1, size / 2)
        turtle.right(90)
        ice_fractal_1_mirror(order - 1, size / 4)
        turtle.right(180)
        ice_fractal_1_mirror(order - 1, size / 4)
        turtle.right(90)
        ice_fractal_1_mirror(order - 1, size / 2)


def ice_fractal_2(order: int, size: float) -> None:
    """
    Draw second version of ice fractal.
    
    Args:
        order: Recursion depth
        size: Segment length
    
    Returns:
        None
    """
    if order == 0:
        turtle.forward(size)
    else:
        ice_fractal_2(order - 1, size / 2)
        turtle.left(120)
        ice_fractal_2(order - 1, size / 4)
        turtle.right(180)
        ice_fractal_2(order - 1, size / 4)
        turtle.left(120)
        ice_fractal_2(order - 1, size / 4)
        turtle.right(180)
        ice_fractal_2(order - 1, size / 4)
        turtle.left(120)
        ice_fractal_2(order - 1, size / 2)


def symmetric_ray(order: int, size: float) -> None:
    """
    Draw symmetric ray with fractal on both sides.
    
    Args:
        order: Recursion depth
        size: Segment length
    
    Returns:
        None
    """
    ice_fractal_1(order, size)
    turtle.backward(size)
    ice_fractal_1_mirror(order, size)
    turtle.backward(size)


def ice_snowflake(order: int, size: float) -> None:
    """
    Draw snowflake with symmetric rays from center.
    
    Args:
        order: Recursion depth
        size: Ray length
    
    Returns:
        None
    """
    for _ in range(6):
        symmetric_ray(order, size)
        turtle.right(60)


def draw_ice_fractal_1(level: int, size: int) -> None:
    """
    Draw first ice fractal.
    
    Args:
        level: Recursion level
        size: Fractal size
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(-200, 0)
    turtle.pendown()
    ice_fractal_1(level, size)


def draw_ice_fractal_2(level: int, size: int) -> None:
    """
    Draw second ice fractal.
    
    Args:
        level: Recursion level
        size: Fractal size
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(-200, 0)
    turtle.pendown()
    ice_fractal_2(level, size)


def draw_ice_snowflake(level: int, size: int) -> None:
    """
    Draw ice crystal snowflake.
    
    Args:
        level: Recursion level
        size: Snowflake size
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(0, 0)
    turtle.pendown()
    ice_snowflake(level, size)



def hilbert_curve(level: int, angle: int, step: float) -> None:
    """
    Draw Hilbert space-filling curve.
    
    Args:
        level: Recursion depth
        angle: Rotation angle
        step: Step size
    
    Returns:
        None
    """
    if level == 0:
        return

    turtle.right(angle)
    hilbert_curve(level - 1, -angle, step)
    turtle.forward(step)
    turtle.left(angle)
    hilbert_curve(level - 1, angle, step)
    turtle.forward(step)
    hilbert_curve(level - 1, angle, step)
    turtle.left(angle)
    turtle.forward(step)
    hilbert_curve(level - 1, -angle, step)
    turtle.right(angle)


def draw_hilbert_curve(level: int, size: int) -> None:
    """
    Draw complete Hilbert curve.
    
    Args:
        level: Recursion level
        size: Curve size
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(-size / 2.0, size / 2.0)
    turtle.pendown()
    
    step_size = size / (2 ** level - 1) if level > 0 else size
    hilbert_curve(level, 90, step_size)



def dragon_curve(order: int, size: float, direction: int = 1) -> None:
    """
    Draw Dragon Curve fractal.
    
    Args:
        order: Recursion depth
        size: Segment length
        direction: Rotation direction
    
    Returns:
        None
    """
    if order == 0:
        turtle.forward(size)
    else:
        dragon_curve(order - 1, size / 1.41421, 1)
        turtle.right(90 * direction)
        dragon_curve(order - 1, size / 1.41421, -1)


def get_dragon_angle(recursion_depth: int) -> int:
    """
    Calculate initial rotation angle for Dragon Curve.
    
    Args:
        recursion_depth: Recursion level
    
    Returns:
        Rotation angle in degrees
    """
    known_angles = {
        0: 0, 1: 45, 2: 90, 3: 135, 4: -90, 12: 180
    }
    
    return known_angles.get(recursion_depth, (45 * recursion_depth) % 360)


def draw_dragon_curve(level: int, size: int) -> None:
    """
    Draw complete Dragon curve.
    
    Args:
        level: Recursion level
        size: Curve size
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(-100, 50)
    turtle.pendown()
    
    angle = get_dragon_angle(level)
    
    if angle >= 0:
        turtle.left(angle)
    else:
        turtle.right(abs(angle))
    
    dragon_curve(level, size)



def minkowski_curve(order: int, size: float) -> None:
    """
    Draw Minkowski curve fractal.
    
    Args:
        order: Recursion depth
        size: Segment length
    
    Returns:
        None
    """
    if order == 0:
        turtle.forward(size)
    else:
        minkowski_curve(order - 1, size / 4)
        turtle.left(90)
        minkowski_curve(order - 1, size / 4)
        turtle.right(90)
        minkowski_curve(order - 1, size / 4)
        turtle.right(90)
        minkowski_curve(order - 1, size / 4)
        minkowski_curve(order - 1, size / 4)
        turtle.left(90)
        minkowski_curve(order - 1, size / 4)
        turtle.left(90)
        minkowski_curve(order - 1, size / 4)
        turtle.right(90)
        minkowski_curve(order - 1, size / 4)


def draw_minkowski_curve(level: int, size: int) -> None:
    """
    Draw complete Minkowski curve.
    
    Args:
        level: Recursion level
        size: Curve length
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(-size / 2, 0)
    turtle.pendown()
    minkowski_curve(level, size)



def wave_curve(order: int, size: float) -> None:
    """
    Draw wave-like fractal curve.
    
    Args:
        order: Recursion depth
        size: Segment length
    
    Returns:
        None
    """
    if order == 0:
        turtle.forward(size)
    else:
        wave_curve(order - 1, size / 3)
        turtle.left(90)
        wave_curve(order - 1, size / 3)
        turtle.right(90)
        wave_curve(order - 1, size / 3)
        turtle.right(90)
        wave_curve(order - 1, size / 3)
        turtle.left(90)
        wave_curve(order - 1, size / 3)


def draw_wave_curve(level: int, size: int) -> None:
    """
    Draw complete wave curve.
    
    Args:
        level: Recursion level
        size: Curve length
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(-200, 0)
    turtle.pendown()
    wave_curve(level, size)



def square_spiral(order: int, size: float) -> None:
    """
    Draw Square Spiral fractal.
    
    Args:
        order: Recursion depth
        size: Base size
    
    Returns:
        None
    """
    if order == 0:
        for _ in range(4):
            turtle.forward(size)
            turtle.left(90)
    else:
        for _ in range(4):
            turtle.forward(size)
            turtle.left(90)

        turtle.forward(size * 0.1)
        turtle.left(90)
        turtle.forward(size * 0.1)
        turtle.right(90)

        square_spiral(order - 1, size * 0.8)


def draw_square_spiral(level: int, size: int) -> None:
    """
    Draw complete square spiral.
    
    Args:
        level: Recursion level
        size: Outer square size
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(-100, -100)
    turtle.pendown()
    square_spiral(level, size)



def growing_circles_fractal(order: int, size: float) -> None:
    """
    Draw fractal with increasing number of circles.
    
    Args:
        order: Recursion depth
        size: Base size
    
    Returns:
        None
    """
    if order == 0:
        return

    num_circles = order
    radius = size / (order * 2)
    distance = size / 2 - radius

    for i in range(num_circles):
        angle = i * (360 / num_circles)
        x = distance * math.cos(math.radians(angle))
        y = distance * math.sin(math.radians(angle))

        turtle.penup()
        turtle.goto(x, y - radius)
        turtle.pendown()
        turtle.circle(radius)

        if order > 1:
            current_pos = turtle.position()
            current_heading = turtle.heading()

            turtle.penup()
            turtle.goto(x, y)
            turtle.pendown()

            growing_circles_fractal(order - 1, radius * 2)

            turtle.penup()
            turtle.goto(current_pos)
            turtle.setheading(current_heading)
            turtle.pendown()


def draw_growing_circles(level: int, size: int) -> None:
    """
    Draw complete growing circles fractal.
    
    Args:
        level: Recursion level
        size: Base size
    
    Returns:
        None
    """
    clear_screen()
    turtle.penup()
    turtle.goto(0, 0)
    turtle.pendown()
    growing_circles_fractal(level, size)



def show_menu() -> None:
    """
    Display main menu with fractal options.
    
    Returns:
        None
    """
    print("\n" + ru.MENU_HEADER)
    print(f"               {ru.PROGRAM_TITLE}")
    print(ru.MENU_HEADER)
    print(ru.KOCH_FAMILY)
    print("  1.", ru.KOCH_CURVE)
    print("  2.", ru.KOCH_SNOWFLAKE)
    print("  3.", ru.MINKOWSKI_CURVE)
    
    print("\n" + ru.ICE_CRYSTALS)
    print("  4.", ru.ICE_FRACTAL_1)
    print("  5.", ru.ICE_FRACTAL_2)
    print("  6.", ru.ICE_SNOWFLAKE)
    
    print("\n" + ru.SPACE_FILLING)
    print("  7.", ru.HILBERT_CURVE)
    print("  8.", ru.DRAGON_CURVE)
    
    print("\n" + ru.OTHER_FRACTALS)
    print("  9.", ru.LEVY_CURVE)
    print("  10.", ru.WAVE_CURVE)
    print("  11.", ru.SQUARE_SPIRAL)
    print("  12.", ru.GROWING_CIRCLES)
    
    print(f"\n  0. {ru.EXIT}")
    print(ru.MENU_FOOTER)


def get_fractal_parameters(fractal_name: str) -> Tuple[int, int]:
    """
    Get parameters for specific fractal type.
    
    Args:
        fractal_name: Name of selected fractal
    
    Returns:
        Tuple of (level, size)
    """
    print(f"\n--- {fractal_name} ---")
    
    match fractal_name:
        case ru.LEVY_CURVE:
            level = int(input(ru.LEVY_LEVEL_PROMPT))
            size = int(input(ru.LEVY_LENGTH_PROMPT))

        case ru.DRAGON_CURVE:
            level = int(input(ru.DRAGON_LEVEL_PROMPT))
            size = int(input(ru.DRAGON_LENGTH_PROMPT))
        
        case ru.HILBERT_CURVE:
            level = int(input(ru.HILBERT_LEVEL_PROMPT))
            size = 200
        
        case ru.WAVE_CURVE:
            level = int(input(ru.WAVE_LEVEL_PROMPT))
            size = int(input(ru.WAVE_LENGTH_PROMPT))
        
        case ru.GROWING_CIRCLES:
            level = int(input(ru.CIRCLES_LEVEL_PROMPT))
            size = int(input(ru.CIRCLES_SIZE_PROMPT))
        
        case ru.SQUARE_SPIRAL:
            level = int(input(ru.SPIRAL_LEVEL_PROMPT))
            size = int(input(ru.SPIRAL_SIZE_PROMPT))
        
        case _:
            level = int(input(ru.ENTER_RECURSION_LEVEL))
            size = int(input(ru.ENTER_SIZE))
    
    return level, size


def main() -> None:
    """
    Main program loop with fractal selection.
    
    Returns:
        None
    """
    fractal_functions = {
        '1': (ru.KOCH_CURVE, draw_koch_curve),
        '2': (ru.KOCH_SNOWFLAKE, draw_koch_snowflake),
        '3': (ru.MINKOWSKI_CURVE, draw_minkowski_curve),
        '4': (ru.ICE_FRACTAL_1, draw_ice_fractal_1),
        '5': (ru.ICE_FRACTAL_2, draw_ice_fractal_2),
        '6': (ru.ICE_SNOWFLAKE, draw_ice_snowflake),
        '7': (ru.HILBERT_CURVE, draw_hilbert_curve),
        '8': (ru.DRAGON_CURVE, draw_dragon_curve),
        '9': (ru.LEVY_CURVE, draw_levy_curve),
        '10': (ru.WAVE_CURVE, draw_wave_curve),
        '11': (ru.SQUARE_SPIRAL, draw_square_spiral),
        '12': (ru.GROWING_CIRCLES, draw_growing_circles)
    }

    while True:
        show_menu()
        choice = input(ru.SELECT_FRACTAL).strip()
        
        if choice == '0':
            print(ru.EXIT_MESSAGE)
            break
        
        if choice in fractal_functions:
            fractal_name, draw_function = fractal_functions[choice]
            try:
                level, size = get_fractal_parameters(fractal_name)
                draw_function(level, size)
                print(f"\n{fractal_name} {ru.COMPLETED_MESSAGE}!")
            except ValueError:
                print(ru.INVALID_INPUT)
            except Exception as e:
                print(f"{ru.DRAWING_ERROR}: {e}")
        else:
            print(ru.INVALID_SELECTION)
        
        input(f"\n{ru.PRESS_CONTINUE}")
    
    turtle.bye()


if __name__ == "__main__":
    main()