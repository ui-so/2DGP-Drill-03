from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_top():
    print('Moving top')
    for x in range(0,780,5):
        draw_boy(x,550)
    pass


def move_right():
    print('Moving right')
    for y in range(550,40,-5):
        draw_boy(780,y)
    pass


def move_bottom():
    print('Moving bottom')
    for x in range(780,20,-5):
        draw_boy(x,40)
    pass


def move_left():
    print('Moving left')
    for y in range(40,550,5):
        draw_boy(20,y)
    pass


def move_retangle():
    print('move rectangle')
    move_top()
    move_right()
    move_bottom()
    move_left()
    pass


def move_circle():
    r=200
    for degree in range(0, 360):
        x = r*math.cos(math.radians(degree)) +400
        y = r*math.sin(math.radians(degree)) +300

        draw_boy(x, y)

    print('move circle')
    pass


def move_triangle_left():
    x = 0
    for y in range(40,560,7):
        x = x + 5.2
        draw_boy(x, y)
    pass


def move_triangle_right():
    x = 400
    for y in range(560,40,-7):
        x = x + 5.2
        draw_boy(x, y)
    pass


def move_triangle():
    # move_triangle_left()
    move_triangle_right()
    # move_bottom()
    print('move triangle')
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.05)



while True:
    # move_circle()
    # move_retangle()
    move_triangle()

    # break

close_canvas()
