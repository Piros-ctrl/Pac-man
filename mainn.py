import pygame
from src import player
from wheell.mazegenerator import MazeGenerator
import time

pygame.init()

WIDTH = 850
HEIGHT = 990

MAZE_X = 105
MAZE_Y = 220
MAZE_WIDTH = 639

MAZE_HEIGHT = 635

ROWS = 20
COLUMNS = 20

CELL_WIDTH = MAZE_WIDTH / COLUMNS
CELL_HEIGHT = MAZE_HEIGHT / ROWS


screen = pygame.display.set_mode((WIDTH, HEIGHT))
menu_img = pygame.image.load("assets/menu.jpeg")

game_img = pygame.image.load("assets/game.png")

highscores = pygame.image.load("assets/highscores.png")

start_game = pygame.image.load("assets/start_game.png")
start_game_normal = pygame.transform.scale(start_game, (330, 60))

start_game_hover = pygame.image.load("assets/H2.png")
start_game_hover = pygame.transform.scale(start_game_hover, (330, 60))

instructions = pygame.image.load("assets/instructions.png")
instructions_normal = pygame.transform.scale(instructions, (330, 60))

instructions_hover = pygame.image.load("assets/H3.png")
instructions_hover = pygame.transform.scale(instructions_hover, (330, 60))

view_highscores = pygame.image.load("assets/view_highscores.png")
view_highscores_normal = pygame.transform.scale(view_highscores, (330, 60))

view_highscores_hover = pygame.image.load("assets/H4.png")
view_highscores_hover = pygame.transform.scale(view_highscores_hover, (330, 60))

exit = pygame.image.load("assets/exit.png")
exit_normal = pygame.transform.scale(exit, (330, 60))

exit_hover = pygame.image.load("assets/H1.png")
exit_hover = pygame.transform.scale(exit_hover, (330, 60))

back = pygame.image.load("assets/back.png")
back_normal = pygame.transform.scale(back, (150, 150))

back_hover = pygame.image.load("assets/Hb.png")
back_hover = pygame.transform.scale(back_hover, (150, 150))

pacman_W1 = pygame.image.load("assets/W1.png")
pacman_W1 = pygame.transform.scale(pacman_W1, (CELL_WIDTH, CELL_HEIGHT))

pacman_W2 = pygame.image.load("assets/W2.png")
pacman_W2 = pygame.transform.scale(pacman_W2, (CELL_WIDTH, CELL_HEIGHT))

pacman_W3 = pygame.image.load("assets/W3.png")
pacman_W3 = pygame.transform.scale(pacman_W3, (CELL_WIDTH, CELL_HEIGHT))

pacman_E1 = pygame.image.load("assets/E1.png")
pacman_E1 = pygame.transform.scale(pacman_E1, (CELL_WIDTH, CELL_HEIGHT))

pacman_E2 = pygame.image.load("assets/E2.png")
pacman_E2 = pygame.transform.scale(pacman_E2, (CELL_WIDTH, CELL_HEIGHT))

pacman_E3 = pygame.image.load("assets/E3.png")
pacman_E3 = pygame.transform.scale(pacman_E3, (CELL_WIDTH, CELL_HEIGHT))

pacman_N1 = pygame.image.load("assets/N1.png")
pacman_N1 = pygame.transform.scale(pacman_N1, (CELL_WIDTH, CELL_HEIGHT))

pacman_N2 = pygame.image.load("assets/N2.png")
pacman_N2 = pygame.transform.scale(pacman_N2, (CELL_WIDTH, CELL_HEIGHT))

pacman_N3 = pygame.image.load("assets/N3.png")
pacman_N3 = pygame.transform.scale(pacman_N3, (CELL_WIDTH, CELL_HEIGHT))

pacman_S1 = pygame.image.load("assets/S1.png")
pacman_S1 = pygame.transform.scale(pacman_S1, (CELL_WIDTH, CELL_HEIGHT))

pacman_S2 = pygame.image.load("assets/S2.png")
pacman_S2 = pygame.transform.scale(pacman_S2, (CELL_WIDTH, CELL_HEIGHT))

pacman_S3 = pygame.image.load("assets/S3.png")
pacman_S3 = pygame.transform.scale(pacman_S3, (CELL_WIDTH, CELL_HEIGHT))

pacman_imgs = {
    "W" : [pacman_E1, pacman_E2, pacman_E3],
    "E" : [pacman_W1, pacman_W2, pacman_W3],
    "N" : [pacman_N1, pacman_N2, pacman_N3],
    "S" : [pacman_S1, pacman_S2, pacman_S3]
}

start_butt = pygame.Rect(288, 457, 277, 38)
instructions_butt = pygame.Rect(281, 516, 290, 38)
view_highscores_butt = pygame.Rect(282, 576, 290, 38)
exit_butt = pygame.Rect(322, 638, 209, 38)
back_butt = pygame.Rect(33, 33, 67, 67)

game_state = "menu"
running = True
clock = pygame.time.Clock()
111,227

def line(x, y , dx, dy, size):
    if y == dy:
        for lx in range(dx - x):
            for i in range(size):
                maze_surface.set_at((x + lx + i, y + i),(30, 150, 255))
    if x == dx:
        for ly in range(dy - y):
            for i in range(size):
                maze_surface.set_at((x + i, y + ly + i),(30, 150, 255))
# 540
# 427
# pacman_x = MAZE_X + round(MAZE_WIDTH/2) + 2
# pacman_y = MAZE_Y + round(MAZE_HEIGHT/2) + 2
# print(pacman_x)
# print(pacman_y)
game = True
ii = 0
while running:
    mouse_pos = pygame.mouse.get_pos()
    # print(mouse_pos)

    if game_state == "menu":
        clock.tick(60)
        while game_state == "menu":
            mouse_pos = pygame.mouse.get_pos()
            h = True

            menu = ["s", "i", "v", "e"]
            screen.blit(menu_img, (0,0))
            poss = "s"

            if start_butt.collidepoint(mouse_pos):
                ii = 0
                h = False
            else:
                start_game = start_game_normal

            if instructions_butt.collidepoint(mouse_pos):
                ii = 1
                h = False
            else:
                instructions = instructions_normal

            if view_highscores_butt.collidepoint(mouse_pos):
                ii = 2
                h = False
            else:
                view_highscores = view_highscores_normal

            if exit_butt.collidepoint(mouse_pos):
                ii = 3
                h = False
            else:
                exit = exit_normal
            
            for event in pygame.event.get():
                # print(event)
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        if start_butt.collidepoint(event.pos):
                            game_state = "game"
                        elif view_highscores_butt.collidepoint(event.pos):
                            game_state = "highscores"
                        elif game_state == "game":
                            if back_butt.collidepoint(event.pos):
                                game_state = "menu"
                        elif game_state == "highscores":
                            if back_butt.collidepoint(event.pos):
                                game_state = "menu"
                        elif exit_butt.collidepoint(mouse_pos):
                            running = False
                            game_state = False
                        # elif instructions_butt.collidepoint(mouse_pos):
                        #      game_state = "insructions"

                if event.type == pygame.QUIT:
                    running = False
                    game_state = False

                if event.type == pygame.KEYDOWN and h:
                    poss = menu[ii]

                    if pygame.key.name(event.key) == "down":
                        if poss == "s":
                            start_game = start_game_normal
                            ii = 1
                        elif poss == "i":
                            instructions = instructions_normal
                            ii = 2
                        elif poss == "v":
                            view_highscores = view_highscores_normal
                            ii = 3
                        elif poss == "e":
                            exit = exit_normal
                            ii = 0

                    elif pygame.key.name(event.key) == "up":
                        if poss == "s":
                            start_game = start_game_normal
                            ii = 3
                        elif poss == "i":
                            instructions = instructions_normal
                            ii = 0
                        elif poss == "v":
                            view_highscores = view_highscores_normal
                            ii = 1
                        elif poss == "e":
                            exit = exit_normal
                            ii = 2

            poss = menu[ii]
            if poss == "s":
                start_game = start_game_hover
            elif poss == "i":
                instructions = instructions_hover
            elif poss == "v":
                view_highscores = view_highscores_hover
            elif poss == "e":
                exit = exit_hover

            screen.blit(start_game, (260, 445))
            screen.blit(instructions, (260, 505))
            screen.blit(view_highscores, (260, 565))
            screen.blit(exit, (260, 625))
            pygame.display.flip()
    elif game_state == "game":
        maze = MazeGenerator(size=(ROWS, COLUMNS))
        maze_surface =  pygame.Surface((642,637))
        back_butt.topleft = (33, 33)
        WALL_THICKNESS = 3
        for y, row in enumerate(maze.maze):
            for x, cell in enumerate(row):

                cell_x = x * CELL_WIDTH
                cell_y = y * CELL_HEIGHT

                left = round(cell_x)
                top = round(cell_y)
                right = round(cell_x + CELL_WIDTH)
                bottom = round(cell_y + CELL_HEIGHT)

                if cell & 1:
                    line(
                        left, top, right, top,
                        WALL_THICKNESS
                    )

                if cell & 2:
                    line(
                        right, top, right, bottom,
                        WALL_THICKNESS
                    )

                if cell & 4:
                    line(
                        left, bottom, right, bottom,
                        WALL_THICKNESS
                    )

                if cell & 8:
                    line(
                        left, top, left, bottom,
                        WALL_THICKNESS
                    )

        if ROWS % 2 != 0:
            pacman_x = round((ROWS/2) - 0.5)
            pacman_y = round((COLUMNS/2) - 0.5)
        else:
            pacman_x = round((ROWS/2) - 1)
            pacman_y = round((COLUMNS/2) - 1)

        pla_yer = player.Player(maze, pacman_x, pacman_y, "W")

        move = "E"
        while game:

            old_move = move
            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if pygame.key.name(event.key) == "r":
                        game = False
                        game_state = "menu"
                    elif pygame.key.name(event.key) == "left":
                        move = "W"
                    elif pygame.key.name(event.key) == "right":
                        move = "E"
                    elif pygame.key.name(event.key) == "down":
                        move = "S"
                    elif pygame.key.name(event.key) == "up":
                        move = "N"
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if back_butt.collidepoint(event.pos):
                        game = False
                        game_state = "menu"
                elif event.type == pygame.QUIT:
                    running = False
                    game = False

            old_x = pla_yer.f_x
            old_y = pla_yer.f_y
            if not pla_yer.is_there_wall(move):
                move = old_move

            pla_yer.move(move)

            move_x = pla_yer.f_x - old_x
            move_y = pla_yer.f_y - old_y
            pacman = pacman_imgs[move]

            if move == "W" or move == "E":
                j = 0
                jj = 0
                for i in range(1, 30):
                    mouse_pos = pygame.mouse.get_pos()
                    screen.blit(game_img, (0, 0))
                    screen.blit(maze_surface,(105, 220))
                    screen.blit(pacman[j], (MAZE_X + (CELL_WIDTH * (old_x + move_x * (i/30))), MAZE_Y + (CELL_HEIGHT * pla_yer.f_y)))
                    if back_butt.collidepoint(mouse_pos):
                        back = back_hover
                    else:
                        back = back_normal
                    screen.blit(back, (-10, -10))
                    pygame.display.flip()
                    time.sleep(0.006)
                    jj += 1
                    if jj == 10: 
                        jj = 0
                        j += 1
                        if j == 3:
                            j = 0
            else:
                j = 0
                jj = 0
                for i in range(1, 30):
                    mouse_pos = pygame.mouse.get_pos()
                    screen.blit(game_img, (0, 0))
                    screen.blit(maze_surface,(105, 220))
                    screen.blit(pacman[j], (MAZE_X + (CELL_WIDTH * pla_yer.f_x), MAZE_Y + (CELL_HEIGHT * (old_y + move_y * (i/30)))))
                    if back_butt.collidepoint(mouse_pos):
                        back = back_hover
                    else:
                        back = back_normal
                    screen.blit(back, (-10, -10))
                    pygame.display.flip()
                    time.sleep(0.006)
                    jj += 1
                    if jj == 10: 
                        jj = 0
                        j += 1
                        if j == 3:
                            j = 0

        game = True

    elif game_state == "highscores":
        back_butt.topleft = (405, 840)
        if back_butt.collidepoint(mouse_pos):
            back = back_hover
        else:
            back = back_normal
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if back_butt.collidepoint(event.pos):
                        game_state = "menu"
        screen.blit(highscores, (0, 0))
        screen.blit(back, (363, 797))

    pygame.display.flip()
