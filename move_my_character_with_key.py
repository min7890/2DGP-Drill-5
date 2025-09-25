from pico2d import *

TUK_WIDTH, TUK_HEIGHT = 1280, 1024
open_canvas(TUK_WIDTH, TUK_HEIGHT)
tuk_ground = load_image('TUK_GROUND.png')

character = load_image('animation_sheet.png')

def handle_evenets():
    global running, dir_x, dir_y

    global x, y
    global prev_move

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False

        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_LEFT:
                print("Left Key Down")
                dir_x -= 1
                prev_move = 0
            elif event.key == SDLK_RIGHT:
                dir_x += 1
                prev_move = 1
                print("Right Key Down")
            elif event.key == SDLK_UP:
                dir_y += 1
                print("Up Key Down")
            elif event.key == SDLK_DOWN:
                dir_y -= 1
                print("Down Key Down")
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_LEFT:
                dir_x += 1
                prev_move = 0
                print("Left Key Up")
            elif event.key == SDLK_RIGHT:
                dir_x -= 1
                prev_move = 1
                print("Right Key Up")
            elif event.key == SDLK_UP:
                dir_y -= 1
                print("Up Key Up")
            elif event.key == SDLK_DOWN:
                dir_y += 1
                print("Down Key Up")


    pass


running = True
x = TUK_WIDTH // 2
y = TUK_HEIGHT // 2
frame = 0
dir_x = 0
dir_y = 0
prev_move = 0 # 0:기본,왼쪽, 1:오른쪽


def isInGround(x, y, dir_x, dir_y):
    if dir_x == 1:
        if x > TUK_WIDTH - 25:
            return False
    elif dir_x == -1:
        if x < 25:
            return False

    if dir_y == 1:
        if y > TUK_HEIGHT - 110:
            return False
    elif dir_y == -1:
        if y < 110:
            return False


    return True
    pass


def move_left():
    if dir_x == -1:
        character.clip_draw(frame * 100, 0, 100, 100, x, y)
    elif prev_move == 0:
        if dir_y == -1 or dir_y == 1:
            character.clip_draw(frame * 100, 0, 100, 100, x, y)
    print("Move Left")
    pass


def move_right():
    if dir_x == 1:
        character.clip_draw(frame * 100, 100, 100, 100, x, y)
    elif prev_move == 1:
        if dir_y == -1 or dir_y == 1:
            character.clip_draw(frame * 100, 100, 100, 100, x, y)
    print("Move Right")
    pass


def idle():
    if dir_x == 0 and dir_y == 0:
        if prev_move == 0:
            character.clip_draw(frame * 100, 200, 100, 100, x, y)
        elif prev_move == 1:
            character.clip_draw(frame * 100, 300, 100, 100, x, y)
    print("Idle")
    pass


while running:
    clear_canvas()

    tuk_ground.draw(TUK_WIDTH // 2, TUK_HEIGHT // 2)
    # character.clip_draw(frame * 100, 100, 100, 100, x, y)
    move_left()
    move_right()
    idle()

    update_canvas()
    handle_evenets()
    frame = (frame + 1) % 8
    if isInGround(x, y, dir_x, dir_y):
        x += dir_x * 5
        y += dir_y * 5
    delay(0.05)

    pass

close_canvas()