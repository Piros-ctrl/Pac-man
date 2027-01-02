import pygame
from ..backend.score import Score_data

class HighscoresScreen:
    def __init__(self, app):
        self.app = app
        self.font = pygame.font.Font("assets/font.ttf", 30)
        self.playrs_infos = Score_data()

    def update(self, mouse_pos):
        app = self.app
        app.back_rect.topleft = (405, 840)
        back_image = app.back_image(mouse_pos)
        y = 470
        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if app.back_rect.collidepoint(event.pos):
                        app.state = "menu"
            elif event.type == pygame.QUIT:
                self.app.running = False
        print(mouse_pos)
        app.screen.blit(app.assets.highscores, (0, 0))
        app.screen.blit(back_image, (363, 797))
        highscores = self.playrs_infos.load_score_file()
        if len(highscores) > 0:
            for data in highscores:
                name = self.font.render(data["player"].replace(" ", ""), True, (211, 211, 211))
                score = self.font.render(str(data["score"]), True, (211, 211, 211))
                app.screen.blit(name, (295, y))
                app.screen.blit(score, (570, y))
                y += 30




            
        