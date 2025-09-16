from pico2d import *

open_canvas()

boy = load_image('character.png')

def move_retangle():
    print('move rectangle')
    pass


def move_circle():
    clear_canvas_now()
    boy.draw_now(400,300)
    delay(0.1)
    print('move circle')
    pass


while True:
    move_circle()
    move_retangle()


close_canvas()
