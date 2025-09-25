from pico2d import *

TUK_WIDTH, TUK_HEIGHT = 1280, 1024
open_canvas(TUK_WIDTH, TUK_HEIGHT)
tuk_ground = load_image('TUK_GROUND.png')



def handle_evenets():
    global running

    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False

        elif event.type == SDL_KEYDOWN:
            if event.key == SDLK_LEFT:
                print("Left Key Down")
            elif event.key == SDLK_RIGHT:
                print("Right Key Down")
            elif event.key == SDLK_UP:
                print("Up Key Down")
            elif event.key == SDLK_DOWN:
                print("Down Key Down")
            elif event.key == SDLK_ESCAPE:
                running = False
        elif event.type == SDL_KEYUP:
            if event.key == SDLK_LEFT:
                print("Left Key Up")
            elif event.key == SDLK_RIGHT:
                print("Right Key Up")
            elif event.key == SDLK_UP:
                print("Up Key Up")
            elif event.key == SDLK_DOWN:
                print("Down Key Up")


    pass


running = True

while running:
    clear_canvas()

    tuk_ground.draw(TUK_WIDTH // 2, TUK_HEIGHT // 2)

    update_canvas()
    handle_evenets()

    pass

close_canvas()