import socket
import pygame
from protocol_to_fireboy_and_watergirl import send_protocol,receive_protocol

#constants
window_width = 800
window_height = 500

pink = (255, 20, 147)

fireboy_x = 100
fireboy_y =400

watergirl_x = 100
watergirl_y = 300

ip = "127.0.0.1"
port = 5000
MAX_PACKET = 1024

send = False


my_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
my_socket.connect((ip, port))

# init screen
pygame.init()
clock = pygame.time.Clock()
size = (window_width, window_height)
screen = pygame.display.set_mode(size)
pygame.display.set_caption("Fireboy and Watergirl")

#fill screen and show
background = pygame.image.load('ass_ets/final pick of level one for real.png')
background = pygame.transform.scale(background, (window_width, window_height))

lose = pygame.image.load('ass_ets/lose.png')
lose = pygame.transform.scale(lose, (window_width, window_height))

victory = pygame.image.load('ass_ets/victory.png')
victory = pygame.transform.scale(victory, (window_width, window_height))

yellow_floor = pygame.image.load('ass_ets/gold_floor_shorter_105x28.png')
purple_floor = pygame.image.load('ass_ets/purple_floor_105x26.png')
button = pygame.image.load('ass_ets/button.png')
pressed_button = pygame.image.load('ass_ets/pressed_button.png')
lever_up = pygame.image.load('ass_ets/lever_up.png')
lever_down = pygame.image.load('ass_ets/lever_down.png')
red_door = pygame.image.load('ass_ets/red_door.png')
red_open_door = pygame.image.load('ass_ets/red_open_door.png')
blue_door = pygame.image.load('ass_ets/blue_door.png')
blue_open_door = pygame.image.load('ass_ets/blue_open_door.png')
block = pygame.image.load('ass_ets/stone_block_38x38.png')

pygame.display.flip()

fireboy = pygame.image.load('ass_ets/fireboy_pink_35x50.png').convert()
watergirl = pygame.image.load('ass_ets/watergirl_pink_35x50.png').convert()

yellow_floor.set_colorkey(pink)
purple_floor.set_colorkey(pink)
button.set_colorkey(pink)
pressed_button.set_colorkey(pink)
lever_up.set_colorkey(pink)
lever_down.set_colorkey(pink)
watergirl.set_colorkey(pink)
fireboy.set_colorkey(pink)
red_door.set_colorkey(pink)
red_open_door.set_colorkey(pink)
blue_door.set_colorkey(pink)
blue_open_door.set_colorkey(pink)
block.set_colorkey(pink)

screen.blit(background, (0, 0))
screen.blit(block, (115, 143))
screen.blit(button, (500, 260))
screen.blit(lever_up, (250, 320))
screen.blit(yellow_floor, (10, 250))
screen.blit(purple_floor, (700, 190))
screen.blit(red_door, (650, 20))
screen.blit(blue_door, (700, 20))
screen.blit(fireboy, (fireboy_x, fireboy_y))
screen.blit(watergirl, (watergirl_x, watergirl_y))

pygame.display.flip()

finish=False
while not finish:
    send = False
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            finish=True

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_w:
                send_protocol('move_up',my_socket)
                send = True
    # check if a key is held down
    keys = pygame.key.get_pressed()
    if keys[pygame.K_d]:
        send_protocol('move_right',my_socket)
        send = True


    if keys[pygame.K_a]:
        send_protocol('move_left',my_socket)
        send = True

    if not send:
        send_protocol('idle',my_socket)


    response = receive_protocol(my_socket)

    fireboy_x,fireboy_y,watergirl_x,watergirl_y,lever,y_purple_ceiling,server_button1,server_button2,are_you_winning_son,fire_door,water_door = response.split(',')
    fire_door = int (fire_door)
    water_door = int (water_door)
    are_you_winning_son = int(are_you_winning_son)
    y_purple_ceiling = float(y_purple_ceiling)
    server_button2 = int(server_button2)
    server_button1 = int(server_button1)
    lever = int(lever)
    watergirl_x = float(watergirl_x)
    watergirl_y = float(watergirl_y)
    fireboy_x = float(fireboy_x)
    fireboy_y = float(fireboy_y)






    #render

    if are_you_winning_son  == 1:

        if not fire_door == 2 or not water_door == 2:
            if fire_door == 2:
                pos_red_door = red_open_door
            else:
                pos_red_door = red_door

            if water_door == 2:
                pos_blue_door = blue_open_door
            else:
                pos_blue_door = blue_door

            if server_button2 == 2:
                pos_button2 = pressed_button
            else:
                pos_button2 = button

            if server_button1 == 2:
                pos_button1 = pressed_button
            else:

                pos_button1 = button

            if lever % 2 == 0:
                pos_lever = lever_up
                x_of_yellow_floor = 250
                y_of_lever = 320

            else:
                pos_lever = lever_down
                x_of_yellow_floor = 1000
                y_of_lever = 330

            screen.blit(background, (0, 0))
            screen.blit(block, (115, 143))
            screen.blit(pos_button1, (500, 258))
            screen.blit(pos_button2, (600, 168))
            screen.blit(yellow_floor, (10, x_of_yellow_floor))
            screen.blit(purple_floor, (700, y_purple_ceiling + 40))
            screen.blit(pos_red_door, (650, 20))
            screen.blit(pos_blue_door, (700, 20))
            screen.blit(pos_lever, (250, y_of_lever))
            screen.blit(fireboy, (fireboy_x, fireboy_y))
            screen.blit(watergirl, (watergirl_x, watergirl_y))
            pygame.display.flip()
            clock.tick(60)

        else:
            screen.blit(victory, (0, 0))
            pygame.display.flip()
            clock.tick(60)





    elif are_you_winning_son == 2:
        screen.blit(lose,(0,0))
        pygame.display.flip()
        clock.tick(60)


pygame.quit()

