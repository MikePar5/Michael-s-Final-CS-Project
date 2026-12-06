'''
Michael Parrish
I created a scene from the game, "Getting over it." I added the main character sitting in his cauldron, holding his axe, and ready to go out on his journey.

'''


# loads the Turtle graphics module, which is a built-in library in Python
import turtle
import math

def setup_turtle():
    """Initialize turtle with standard settings"""
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    screen = turtle.Screen()
    screen.title("Turtle Graphics Assignment")
    return t, screen


def draw_rectangle(t, width, height, fill_color=None):
    """Draw a rectangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(2):
        t.forward(width)
        t.right(90)
        t.forward(height)
        t.right(90)
    if fill_color:
        t.end_fill()

def draw_square(t, size, fill_color=None):
    """Draw a square with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.right(90)
    if fill_color:
        t.end_fill()


def draw_triangle(t, size, fill_color=None):
    """Draw an equilateral triangle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    for _ in range(3):
        t.forward(size)
        t.right(120)
    if fill_color:
        t.end_fill()


def draw_circle(t, radius, fill_color=None):
    """Draw a circle with optional fill"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    t.circle(radius)
    if fill_color:
        t.end_fill()


def draw_polygon(t, sides, size, fill_color=None):
    """Draw a regular polygon with given number of sides"""
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
    angle = 360 / sides
    for _ in range(sides):
        t.forward(size)
        t.right(angle)
    if fill_color:
        t.end_fill()

def draw_curve(t, length, curve_factor, segments=10, fill_color=None):
    """
    Draw a curved line using small line segments
    
    Parameters:
    - t: turtle object
    - length: total length of the curve
    - curve_factor: positive for upward curve, negative for downward curve
    - segments: number of segments (higher = smoother curve)
    - fill_color: optional color to fill if creating a closed shape
    """
    if fill_color:
        t.fillcolor(fill_color)
        t.begin_fill()
        
    segment_length = length / segments
    # Save the original heading
    original_heading = t.heading()
    
    for i in range(segments):
        # Calculate the angle for this segment
        angle = curve_factor * math.sin(math.pi * i / segments)
        t.right(angle)
        t.forward(segment_length)
        t.left(angle)  # Reset the angle for the next segment
    
    # Reset to original heading
    t.setheading(original_heading)
    
    if fill_color:
        t.end_fill()
        
def jump_to(t, x, y):
    """Move turtle without drawing"""
    t.penup()
    t.goto(x, y)
    t.pendown()


#YOU MUST add function calls in this draw_scence function defintion
# to create your scence (No statements outside of function definiions)
def draw_scene(t):
    """Draw a colorful scene with various shapes"""
    # Set background color
    screen = t.getscreen()
    screen.bgcolor("skyblue")
    #Added Sun Element
    jump_to(t, -220, 170)
    draw_circle(t,50, "yellow") 
    
    #Added cloud feature to the sky
    jump_to(t, 170, 145)
    draw_circle(t, 20, fill_color="gainsboro")  
    jump_to(t, 200, 155)
    draw_circle(t, 35, fill_color="white")     
    jump_to(t, 225, 150)
    draw_circle(t, 27, fill_color="white")     
    jump_to(t, 185, 140)
    draw_circle(t, 21, fill_color="white")

    #Added the ground floor
    jump_to(t, -400, -100)
    draw_rectangle(t, 800, 200, "palegoldenrod")

    #Added a formation of rocks to add depth to the scene
    jump_to(t, 150, -140)
    draw_circle(t, 20, fill_color="dimgray")
    jump_to(t, 175, -140)
    draw_circle(t, 25, fill_color="gray")
    jump_to(t, 165, -125)
    jump_to(t, 150, -135)
    draw_circle(t, 22, fill_color="gray")
    draw_circle(t, 14, fill_color="lightgray")
    jump_to(t, -210, -135)
    draw_circle(t, 25, fill_color="dimgray")
    jump_to(t, -180, -140)
    draw_circle(t, 35, fill_color="gray")
    jump_to(t, -150, -135)
    draw_circle(t, 22, fill_color="gray")
    jump_to(t, -170, -118)
    draw_circle(t, 18, fill_color="lightgray")

    #Base of cauldron + Body
    jump_to(t, 0, -130)
    draw_circle(t,50, "black")  
    jump_to(t, -25, 40)
    draw_rectangle(t, 45, 90, fill_color="peachpuff")
    jump_to(t, -40, -30)
    draw_triangle(t,80, "black")

    #Facial features and hair
    jump_to(t, 0, 20)
    draw_circle(t, 30, fill_color="peachpuff")
    jump_to(t, -15, 45)
    draw_circle(t, 5, fill_color="white")
    jump_to(t, 15, 45)
    draw_circle(t, 5, fill_color="white")
    jump_to(t, -15, 50)
    draw_circle(t, 1, fill_color="deepskyblue")
    jump_to(t, 15, 50)
    draw_circle(t, 1, fill_color="deepskyblue")
    jump_to(t, 0, -20)
    draw_circle(t, 2, fill_color="sandybrown")
    jump_to(t, -4, 38)
    draw_triangle(t, 8, fill_color="peachpuff")
    jump_to(t, -10, 28)
    draw_curve(t, 20, 40, segments=10, fill_color="lightsalmon")
    jump_to(t, -5, 90)
    draw_rectangle(t, 10, 20, fill_color="orangered")

    #Axe creation
    jump_to(t, 40, 90)
    draw_rectangle(t, 12, 110, fill_color="saddlebrown")
    jump_to(t, 30, 95)
    draw_triangle(t, 40, fill_color="slategray")

    #Added limbs to connect to axe
    jump_to(t, 10, 12)
    draw_rectangle(t, 30, 12, fill_color="peachpuff")
    jump_to(t, -20, 15)
    draw_rectangle(t, 60, 12, fill_color="peachpuff")

    #Removed the cursor from the screen.
    jump_to(t, -800, 15)
    

# This is the main() function that starts off the execution
def main():
    t, screen = setup_turtle()
    draw_scene(t)
    screen.mainloop()

# if this script is executed, call the main() function
# meaning when is file is run directly
if __name__ == "__main__":
    main()