import time
import random
from sense_hat import SenseHat

sense = SenseHat()
sense.clear()

# Colors (R, G, B)
RED = (255, 0, 0)
BLUE = (0, 100, 255)
WHITE = (255, 255, 255)

# Easy Mode Game Variables
bird_x = 1
bird_y = 3.0
velocity = 0.0
gravity = 0.24
flap_strength = -0.85

pipe_x = 7
gap_y = random.randint(1, 4)
score = 0
frame_count = 0
game_over = False

def flap(event):
    global velocity
    if event.action == "pressed":
        velocity = flap_strength

sense.stick.direction_up = flap
sense.stick.direction_middle = flap

def draw_screen():
    sense.clear()
    for y in range(8):
        if y < gap_y or y > gap_y + 2:
            sense.set_pixel(pipe_x, y, BLUE)

    display_y = max(0, min(7, int(round(bird_y))))
    sense.set_pixel(bird_x, display_y, RED)

draw_screen()
time.sleep(1.0)

while not game_over:
    velocity += gravity
    bird_y += velocity

    frame_count += 1
    if frame_count % 3 == 0:
        pipe_x -= 1
        if pipe_x < 0:
            pipe_x = 7
            gap_y = random.randint(1, 4)
            score += 1

    if bird_y < 0 or bird_y > 7:
        game_over = True

    current_bird_y = max(0, min(7, int(round(bird_y))))
    if pipe_x == bird_x:
        if current_bird_y < gap_y or current_bird_y > gap_y + 2:
            game_over = True

    if not game_over:
        draw_screen()
        time.sleep(0.14)

sense.clear(WHITE)
time.sleep(0.3)
sense.show_message(f"Score: {score}", scroll_speed=0.06, text_colour=RED)
sense.clear()