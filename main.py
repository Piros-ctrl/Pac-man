import pygame

pygame.init()

WIDTH = 850
HEIGHT = 990

screen = pygame.display.set_mode((WIDTH, HEIGHT))

menu_img = pygame.image.load("Images/menu.jpeg")

game_img = pygame.image.load("Images/game.png")

highscores = pygame.image.load("Images/highscores.png")

start_game = pygame.image.load("Images/start_game.png")
start_game_normal = pygame.transform.scale(start_game, (330, 60))

start_game_hover = pygame.image.load("Images/H2.png")
start_game_hover = pygame.transform.scale(start_game_hover, (330, 60))

instructions = pygame.image.load("Images/instructions.png")
instructions_normal = pygame.transform.scale(instructions, (330, 60))

instructions_hover = pygame.image.load("Images/H3.png")
instructions_hover = pygame.transform.scale(instructions_hover, (330, 60))

view_highscores = pygame.image.load("Images/view_highscores.png")
view_highscores_normal = pygame.transform.scale(view_highscores, (330, 60))

view_highscores_hover = pygame.image.load("Images/H4.png")
view_highscores_hover = pygame.transform.scale(view_highscores_hover, (330, 60))

exit = pygame.image.load("Images/exit.png")
exit_normal = pygame.transform.scale(exit, (330, 60))

exit_hover = pygame.image.load("Images/H1.png")
exit_hover = pygame.transform.scale(exit_hover, (330, 60))

back = pygame.image.load("Images/back.png")
back_normal = pygame.transform.scale(back, (150, 150))

back_hover = pygame.image.load("Images/Hb.png")
back_hover = pygame.transform.scale(back_hover, (150, 150))

start_butt = pygame.Rect(288, 457, 277, 38)
instructions_butt = pygame.Rect(281, 516, 290, 38)
view_highscores_butt = pygame.Rect(282, 576, 290, 38)
exit_butt = pygame.Rect(322, 638, 209, 38)
back_butt = pygame.Rect(33, 33, 67, 67)

game_state = "menu"
running = True

while running:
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
                # elif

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
    elif game_state == "highscores":
        back_butt.topleft = (405, 840)
        if back_butt.collidepoint(mouse_pos):
            back = back_hover
        else:
            back = back_normal
        screen.blit(highscores, (0, 0))
        screen.blit(back, (363, 797))

    pygame.display.flip()
