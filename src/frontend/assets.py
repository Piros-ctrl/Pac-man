from .config import Config
import pygame

class Assets:
    def __init__(self):
        self.menu = pygame.image.load("assets/menu.jpeg")
        self.game = pygame.image.load("assets/game.png")
        self.highscores = pygame.image.load("assets/highscores.png")
        self.back_normal = self.load("assets/back.png", (150, 150))
        self.back_hover = self.load("assets/Hb.png", (150, 150))
        self.game_over_img = self.load("assets/game_over.png", (500, 200))
        self.game_over_game = self.load("assets/game_over_game.png", (Config.WIDTH, Config.HEIGHT))
        self.continue_hover_img = self.load("assets/continue_hover.png", (300, 125))        
        self.back_pause_img = self.load("assets/back_pause.png", (300, 125))
        self.back_pause_hover_img = self.load("assets/back_pause_hover.png", (300, 125))
        self.pause_img = self.load("assets/pause.png", (400, 400))
        self.blur_img = self.load("assets/blur.png", (Config.WIDTH + 100, Config.HEIGHT + 100))
        self.continue_img = self.load("assets/continue.png", (300, 125))
        self.name_panel_img = self.load("assets/name_panel.png", (500, 400))
        self.save_normal_img = self.load("assets/save.png", (250, 100))
        self.victory_img = self.load("assets/victory.png", (500, 200))
        self.save_hover_img = self.load("assets/save_hover.png", (250, 100))


    @staticmethod
    def load(path, size):
        return pygame.transform.scale(pygame.image.load(path), size)