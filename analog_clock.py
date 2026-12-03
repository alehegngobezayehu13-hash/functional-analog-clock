import math
import turtle
from datetime import datetime

c_radius = 250
no_radius = 205
h_len = 120
m_len = 180
s_len = 200
refresh = 1000

screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.title("Analog Clock")
screen.bgcolor("white")
screen.tracer(0)

def hand(color, width):
    hand = turtle.Turtle()
    hand.hideturtle()
    hand.speed(0)
    hand.color(color)
    hand.pensize(width)
    return hand

h_hand = hand("black", 7)
m_hand = hand("black", 4)
s_hand = hand("black", 2)

def draw_face():
    p = turtle.Turtle() 
    p.hideturtle()
    p.speed(0)
    p.pensize(3)
    p.color("black")
    p.penup()
    p.goto(0, -c_radius)
    p.pendown()
    p.circle(c_radius)
    for i in range(72):
        angle = math.radians(i * 5)
        if i % 6 == 0:
            inner = 220
            p.pensize(4)
        elif i % 6 == 3:
            inner= 230
            p.pensize(3)
        else:
            inner = 237
            p.pensize(1)
        outer = 245
        x1 = inner * math.sin(angle)
        y1 = inner * math.cos(angle)
        x2 = outer* math.sin(angle)
        y2 = outer* math.cos(angle)
        p.penup()
        p.goto(x1, y1)
        p.pendown()
        p.goto(x2, y2)

    p.penup()
    p.color("black")
    for h_num in range(1, 13): 
        ang = math.radians(h_num * 30)
        x = no_radius * math.sin(ang)
        y = no_radius * math.cos(ang)
        p.goto(x, y-14)
        p.write(h_num, align="center", font=("Arial", 20, "normal"))

def hand_angle():
    t_data = datetime.now()
    second = t_data.second
    minute = t_data.minute
    hour = t_data.hour
    s_angle = second * 6
    m_angle = minute * 6
    mi_angle = m_angle + (second / 60) * 6
    hour = hour % 12
    h_angle = hour * 30
    h_angle = h_angle + (minute / 60) * 30
    return h_angle, m_angle, s_angle

def draw_hand(hand, length, angle):
    hand.clear()
    rads = math.radians(angle)
    x = length * math.sin(rads)
    y = length * math.cos(rads)
    hand.penup()
    hand.goto(0, 0)
    hand.pendown()
    hand.goto(x, y)

def update_clock():
    h_ang, m_ang, s_ang = hand_angle() 
    draw_hand(h_hand, h_len, h_ang)
    draw_hand(m_hand, m_len, m_ang)
    draw_hand(s_hand, s_len, s_ang)
    screen.update()
    screen.ontimer(update_clock, refresh)

draw_face()
update_clock()
screen.mainloop()