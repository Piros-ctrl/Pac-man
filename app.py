from src.frontend.menu_screen import MenuScreen
from src.frontend.game_screen import GameScreen
from src.frontend.hight_score_screen import HighscoresScreen
from src.frontend.config import Config
from src.frontend.assets import Assets
from src.backend.score import Score_data
import pygame

class App:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((Config.WIDTH, Config.HEIGHT))
        self.assets = Assets()
        self.back_rect = pygame.Rect(33, 33, 67, 67)
        self.clock = pygame.time.Clock()
        self.state = "menu"
        self.running = True
        self.players = []

        self.players_score = Score_data()
        self.menu = MenuScreen(self)
        self.game = GameScreen(self)
        self.highscores = HighscoresScreen(self)

    def back_image(self, mouse_pos):
        if self.back_rect.collidepoint(mouse_pos):
            return self.assets.back_hover
        return self.assets.back_normal

    def run(self):
        while self.running:
            mouse_pos = pygame.mouse.get_pos()

            if self.state == "menu":
                self.menu.run()
            elif self.state == "game":
                self.game.run()
            elif self.state == "highscores":
                self.clock.tick(60)
                self.highscores.update(mouse_pos)

            pygame.display.flip()
        print(self.players)


if __name__ == "__main__":
    # try:
    #     App().run()
    # except BaseException as e:
    #     print(e)
    App().run()