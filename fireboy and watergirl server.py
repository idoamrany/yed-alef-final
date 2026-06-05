import socket
import threading
import pygame
from protocol_to_fireboy_and_watergirl import send_protocol, receive_protocol

# constants
button = False

window_width = 800
window_height = 500

pink = (255, 20, 147)

fireboy_x = 100
fireboy_y = 500

watergirl_x = 100
watergirl_y = 500

yspeed = 1
speed = 2
purple_speed = 0.5
fireboy_gravity = 0
watergirl_gravity = 0

ip = "0.0.0.0"
port = 5000
queue_length = 2

was_someone_on_lever = False
fireboy_on_lever = False
watergirl_on_lever = False
state_lock = threading.Lock()

button_lock = threading.Lock()
fireboy_on_button1 = False
watergirl_on_button1 = False
fireboy_on_button2 = False
watergirl_on_button2 = False

pos_lever = 2
pos_button1 = 1
pos_button2 = 1
are_you_winning_son = 1

y_purple_ceiling = 150

fire_door = 1
water_door = 1

platforms = [
    pygame.Rect(380, 425, 270, 10),
    pygame.Rect(730, 390, 40, 10),
    pygame.Rect(370, 335, 310, 1),
    pygame.Rect(0, 300, 335, 10),
    pygame.Rect(115, 205, 280, 1),
    pygame.Rect(400, 220, 500, 1),
    pygame.Rect(730, y_purple_ceiling - 10, 310, 1),
    pygame.Rect(0, 130, 700, 1),
    pygame.Rect(400, 115, 160, 1),
    pygame.Rect(0, 60, 110, 1),
    pygame.Rect(110, 98, 35, 1),
    pygame.Rect(190, 5, 50, 1),
    pygame.Rect(250, 28, 30, 1),
    pygame.Rect(250, 45, 1000, 1),
    pygame.Rect(580, 28, 30, 1),
]

ceilings = [
    pygame.Rect(380, 340, 270, 1),
    pygame.Rect(115, 210, 260, 1),
    pygame.Rect(390, 230, 500, 1),
    pygame.Rect(0, 140, 600, 1),
    pygame.Rect(600, 150, 90, 1),
    pygame.Rect(730, y_purple_ceiling, 310, 1),
    pygame.Rect(250, 50, 1000, 1),
    pygame.Rect(250, 70, 70, 1),
    pygame.Rect(200, 10, 60, 1),
    pygame.Rect(0, -70, 1000, 1),
    pygame.Rect(0, 360, 220, 1),
]

yellow_ceiling = pygame.Rect(10, 210, 70, 1)
button1 = pygame.Rect(530, 220, 1, 5)
button2 = pygame.Rect(620, 110, 5, 5)
lever = pygame.Rect(275, 300, 1, 1)
yellow_floor = pygame.Rect(380, 340, 270, 1)

my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
my_socket.bind((ip, port))
my_socket.listen(queue_length)


def is_on_platform(hitbox):
    test_hitbox = hitbox.copy()
    test_hitbox.y += 1

    for platform in platforms:
        if test_hitbox.colliderect(platform):
            return True

    return False


def move_left(x, y):
    x -= speed

    if x < 10:
        x = 10
        return x

    if y < 170 and y > 98 and x < 145:
        x = 145

    if y < 170 and y > 60 and x < 110:
        x = 110

    if y < 200 and y > 140 and x < 700:
        x = 700
        return x

    return x


def move_right(x, y):
    x += speed

    if y > 40 and y < 115 and x > 200 and x < 210:
        x = 200

    if x > 690 and y > 390:
        x = 690

    elif x > 760:
        x = 760
        return x

    return x


def move_up(y, x, g, hitbox):
    if y == 435 or is_on_platform(hitbox):
        return 60

    if x >= 700 and y == 390:
        return 60

    return g


def handle_client(client_socket, player_type):

    global fireboy_x
    global fireboy_y
    global fireboy_gravity
    global watergirl_x
    global watergirl_y
    global watergirl_gravity

    global was_someone_on_lever
    global fireboy_on_lever
    global watergirl_on_lever
    global state_lock

    global button_lock
    global fireboy_on_button1
    global watergirl_on_button1
    global fireboy_on_button2
    global watergirl_on_button2

    global pos_lever
    global pos_button1
    global pos_button2
    global y_purple_ceiling
    global platforms
    global ceilings
    global yellow_floor
    global are_you_winning_son
    global fire_door
    global water_door

    while True:

        if player_type == 'fireboy':
            x = fireboy_x
            y = fireboy_y
            gravity = fireboy_gravity

        elif player_type == 'watergirl':
            x = watergirl_x
            y = watergirl_y
            gravity = watergirl_gravity

        hitbox = pygame.Rect(x, y - 60, 40, 60)
        water_hitbox = pygame.Rect(415, 424, 50, 1)
        fire_hitbox = pygame.Rect(560, 424, 60, 2)
        acid_hitbox = pygame.Rect(530, 334, 50, 1)
        fire_door_hitbox = pygame.Rect(680, 25, 10, 1)
        water_door_hitbox = pygame.Rect(720, 25, 10, 1)

        request = receive_protocol(client_socket)

        if request == "move_left":
            x = move_left(x, y)

        elif request == "move_right":
            x = move_right(x, y)

        elif request == "move_up":
            gravity = move_up(y, x, gravity, hitbox)

        elif request == "idle":
            pass

        if gravity > 0:
            gravity -= 1
            y -= yspeed

        else:
            y += yspeed

        hitbox = pygame.Rect(x, y - 60, 40, 60)

        with state_lock:
            if player_type == 'fireboy':
                fireboy_x = x
                fireboy_y = y
                fireboy_gravity = gravity
                fireboy_on_lever = hitbox.colliderect(lever)

            elif player_type == 'watergirl':
                watergirl_x = x
                watergirl_y = y
                watergirl_gravity = gravity
                watergirl_on_lever = hitbox.colliderect(lever)

            someone_on_lever = fireboy_on_lever or watergirl_on_lever

            if someone_on_lever and not was_someone_on_lever:
                pos_lever += 1

            was_someone_on_lever = someone_on_lever

        if hitbox.colliderect(yellow_ceiling) and pos_lever % 2 == 0:
            y = yellow_ceiling.bottom + 60
            hitbox = pygame.Rect(x, y - 60, 40, 60)

        with button_lock:
            if player_type == 'fireboy':
                fireboy_on_button1 = hitbox.colliderect(button1)
                fireboy_on_button2 = hitbox.colliderect(button2)

            elif player_type == 'watergirl':
                watergirl_on_button1 = hitbox.colliderect(button1)
                watergirl_on_button2 = hitbox.colliderect(button2)

            someone_on_button1 = fireboy_on_button1 or watergirl_on_button1
            someone_on_button2 = fireboy_on_button2 or watergirl_on_button2
            someone_on_any_button = someone_on_button1 or someone_on_button2

            if someone_on_button1:
                pos_button1 = 2
            else:
                pos_button1 = 1

            if someone_on_button2:
                pos_button2 = 2
            else:
                pos_button2 = 1

            if someone_on_any_button:
                if y_purple_ceiling < 300:
                    y_purple_ceiling += purple_speed
            else:
                if y_purple_ceiling > 150:
                    y_purple_ceiling -= purple_speed

        platforms[6] = pygame.Rect(730, y_purple_ceiling - 10, 310, 1)
        ceilings[5] = pygame.Rect(730, y_purple_ceiling, 310, 1)

        if player_type == 'fireboy':
            if hitbox.colliderect(fire_hitbox) or hitbox.colliderect(acid_hitbox):
                are_you_winning_son = 2

        if player_type == 'watergirl':
            if hitbox.colliderect(water_hitbox) or hitbox.colliderect(acid_hitbox):
                are_you_winning_son = 2

        if player_type == 'fireboy':
            if hitbox.colliderect(fire_door_hitbox):
                fire_door = 2
            else:
                fire_door = 1

        if player_type == 'watergirl':
            if hitbox.colliderect(water_door_hitbox):
                water_door = 2
            else:
                water_door = 1

        if y > 435:
            y = 435
            gravity = 0
            hitbox = pygame.Rect(x, y - 60, 40, 60)

        for platform in platforms:
            if hitbox.colliderect(platform) and gravity <= 0:
                y = platform.top
                hitbox = pygame.Rect(x, y - 60, 40, 60)

        for ceiling in ceilings:
            if hitbox.colliderect(ceiling) and gravity > 0:
                y = ceiling.bottom + 60
                hitbox = pygame.Rect(x, y - 60, 40, 60)

        if player_type == 'fireboy':
            fireboy_x = x
            fireboy_y = y
            fireboy_gravity = gravity

        elif player_type == 'watergirl':
            watergirl_x = x
            watergirl_y = y
            watergirl_gravity = gravity

        msg = f"{fireboy_x},{fireboy_y},{watergirl_x},{watergirl_y},{pos_lever},{y_purple_ceiling},{pos_button1},{pos_button2},{are_you_winning_son},{fire_door},{water_door}"
        send_protocol(msg, client_socket)


def main():

    first_client_socket, address = my_socket.accept()
    second_client_socket, address = my_socket.accept()

    first_thread = threading.Thread(
        target=handle_client,
        args=(first_client_socket, 'fireboy')
    )
    first_thread.start()

    second_thread = threading.Thread(
        target=handle_client,
        args=(second_client_socket, 'watergirl')
    )
    second_thread.start()


if __name__ == '__main__':
    main()