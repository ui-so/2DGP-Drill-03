from pico2d import *
import math

open_canvas()

character = load_image('character.png')

# 화면 경계값 설정 (캐릭터 크기 32x32 고려)
BORDER_RIGHT = 784  # 800 - 16 (캐릭터 중심점 기준)
BORDER_LEFT = 16    # 캐릭터 중심점 기준
BORDER_TOP = 550    # 600 - 16 (캐릭터 중심점 기준)
BORDER_BOTTOM = 50  # 캐릭터 중심점 기준

def move_rectangle():
    print('Moving in rectangle')
    # top line
    for x in range(BORDER_LEFT, BORDER_RIGHT, 5):
        clear_canvas_now()
        character.draw_now(x, BORDER_TOP)
        delay(0.01)

    # right line
    for y in range(BORDER_TOP, BORDER_BOTTOM, -5):
        clear_canvas_now()
        character.draw_now(BORDER_RIGHT, y)
        delay(0.01)

    # bottom line
    for x in range(BORDER_RIGHT, BORDER_LEFT, -5):
        clear_canvas_now()
        character.draw_now(x, BORDER_BOTTOM)
        delay(0.01)

    # left line
    for y in range(BORDER_BOTTOM, BORDER_TOP, 5):
        clear_canvas_now()
        character.draw_now(BORDER_LEFT, y)
        delay(0.01)

def move_triangle():
    print('Moving in triangle')
    # bottom right to top
    for i in range(0, 100, 1):
        t = i / 100
        x = (1-t) * BORDER_RIGHT + t * 400
        y = (1-t) * BORDER_BOTTOM + t * BORDER_TOP
        clear_canvas_now()
        character.draw_now(x, y)
        delay(0.01)

    # top to bottom left
    for i in range(0, 100, 1):
        t = i / 100
        x = (1-t) * 400 + t * BORDER_LEFT
        y = (1-t) * BORDER_TOP + t * BORDER_BOTTOM
        clear_canvas_now()
        character.draw_now(x, y)
        delay(0.01)

    # bottom left to bottom right
    for i in range(0, 100, 1):
        t = i / 100
        x = (1-t) * BORDER_LEFT + t * BORDER_RIGHT
        y = BORDER_BOTTOM
        clear_canvas_now()
        character.draw_now(x, y)
        delay(0.01)

def move_circle():
    print('Moving in circle')
    cx, cy = 400, 300  # center of circle
    r = 150  # radius를 더 작게 조정
    for deg in range(0, 360, 5):
        x = cx + r * math.cos(math.radians(deg))
        y = cy + r * math.sin(math.radians(deg))
        clear_canvas_now()
        character.draw_now(x, y)
        delay(0.01)

def main():
    while True:
        move_rectangle()
        move_triangle()
        move_circle()

main()
close_canvas()
