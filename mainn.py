import pygame
from wheell.mazegenerator import MazeGenerator
pygame.init()
from pygame import time
import time

WIDTH = 850
HEIGHT = 990

maze = MazeGenerator(size=(50, 50))
MAZE_X = 105
MAZE_Y = 220

MAZE_WIDTH = 639
MAZE_HEIGHT = 635

ROWS = len(maze.maze)
COLUMNS = len(maze.maze[0])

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
                screen.set_at((x + lx + i, y + i),(30, 150, 255))
    if x == dx:
        for ly in range(dy - y):
            for i in range(size):
                screen.set_at((x + i, y + ly + i),(30, 150, 255))


while running:
    clock.tick(60)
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
                # elif instructions_butt.collidepoint(mouse_pos):
                #      game_state = "insructions"

        if event.type == pygame.QUIT:
            running = False
    mouse_pos = pygame.mouse.get_pos()
    print(mouse_pos)

    if game_state == "menu":
        screen.blit(menu_img, (0,0))

        if start_butt.collidepoint(mouse_pos):
            start_game = start_game_hover
        else:
            start_game = start_game_normal

        if instructions_butt.collidepoint(mouse_pos):
            instructions = instructions_hover
        else:
            instructions = instructions_normal

        if view_highscores_butt.collidepoint(mouse_pos):
            view_highscores = view_highscores_hover
        else:
            view_highscores = view_highscores_normal

        if exit_butt.collidepoint(mouse_pos):
            exit = exit_hover
        else:
            exit = exit_normal
    
        screen.blit(start_game, (260, 445))
        screen.blit(instructions, (260, 505))
        screen.blit(view_highscores, (260, 565))
        screen.blit(exit, (260, 625))
    elif game_state == "game":
        back_butt.topleft = (33, 33)
        if back_butt.collidepoint(mouse_pos):
            back = back_hover
        else:
            back = back_normal
        
        screen.blit(game_img, (0, 0))
        screen.blit(back, (-10, -10))
        WALL_THICKNESS = 3

        for y, row in enumerate(maze.maze):
            for x, cell in enumerate(row):

                cell_x = MAZE_X + x * CELL_WIDTH
                cell_y = MAZE_Y + y * CELL_HEIGHT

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

    elif game_state == "highscores":
        back_butt.topleft = (405, 840)
        if back_butt.collidepoint(mouse_pos):
            back = back_hover
        else:
            back = back_normal
        screen.blit(highscores, (0, 0))
        screen.blit(back, (363, 797))

    pygame.display.flip()
