from pico2d import *

open_canvas()

boy = load_image('character.png')

def move_retangle():
    print('move rectangle')
    pass


def move_circle():
    r=200
    for degree in range(0, 360):
        x = r*math.cos(math.radians(degree)) +400
        y = r*math.sin(math.radians(degree)) +300

        clear_canvas_now()
        boy.draw_now(x,y)
        delay(0.1)



    print('move circle')
    pass


while True:
    move_circle()
    move_retangle()

    break

close_canvas()
