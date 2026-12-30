import time

import pygame

from src.ghosts import red,pinky,inky,clyde
from src.player import Player
from wheell.mazegenerator import MazeGenerator


class Config:
    WIDTH = 850
    HEIGHT = 990

    MAZE_X = 105
    MAZE_Y = 220
    MAZE_WIDTH = 639
    MAZE_HEIGHT = 635

    ROWS = 15
    COLUMNS = 15

    CELL_WIDTH = MAZE_WIDTH / COLUMNS
    CELL_HEIGHT = MAZE_HEIGHT / ROWS

    WALL_THICKNESS = 3
    WALL_COLOR = (30, 150, 255)


class Assets:
    def __init__(self):
        self.menu = pygame.image.load("assets/menu.jpeg")
        self.game = pygame.image.load("assets/game.png")
        self.highscores = pygame.image.load("assets/highscores.png")

        self.back_normal = self.load("assets/back.png", (150, 150))
        self.back_hover = self.load("assets/Hb.png", (150, 150))


    @staticmethod
    def load(path, size):
        return pygame.transform.scale(pygame.image.load(path), size)


class MenuButton:
    SIZE = (330, 60)

    def __init__(self, normal_path, hover_path, rect, position):
        self.normal = Assets.load(normal_path, self.SIZE)
        self.hover = Assets.load(hover_path, self.SIZE)
        self.rect = pygame.Rect(rect)
        self.position = position

    def draw(self, screen, selected):
        screen.blit(self.hover if selected else self.normal, self.position)


class MenuScreen:
    def __init__(self, app):
        self.app = app
        self.selected = 0
        self.start = MenuButton(
            "assets/start_game.png", "assets/H2.png",
            (288, 457, 277, 38), (260, 445)
        )
        self.instructions = MenuButton(
            "assets/instructions.png", "assets/H3.png",
            (281, 516, 290, 38), (260, 505)
        )
        self.view_highscores = MenuButton(
            "assets/view_highscores.png", "assets/H4.png",
            (282, 576, 290, 38), (260, 565)
        )
        self.exit = MenuButton(
            "assets/exit.png", "assets/H1.png",
            (322, 638, 209, 38), (260, 625)
        )
        self.buttons = [
            self.start,
            self.instructions,
            self.view_highscores,
            self.exit,
        ]

    def run(self):
        while self.app.state == "menu":
            self.app.clock.tick(60)
            self.update()


    def update(self):
        mouse_pos = pygame.mouse.get_pos()
        keyboard_enabled = True

        self.app.screen.blit(self.app.assets.menu, (0, 0))

        for index, button in enumerate(self.buttons):
            if button.rect.collidepoint(mouse_pos):
                self.selected = index
                keyboard_enabled = False

        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self.handle_click(event.pos)

            if event.type == pygame.QUIT:
                self.app.running = False
                self.app.state = False

            if event.type == pygame.KEYDOWN and keyboard_enabled:
                self.handle_key(pygame.key.name(event.key))

        for index, button in enumerate(self.buttons):
            button.draw(self.app.screen, index == self.selected)
        pygame.display.flip()

    def handle_click(self, click_pos):
        app = self.app
        if self.start.rect.collidepoint(click_pos):
            app.state = "game"
        elif self.view_highscores.rect.collidepoint(click_pos):
            app.state = "highscores"
        elif app.state == "game":
            if app.back_rect.collidepoint(click_pos):
                app.state = "menu"
        elif app.state == "highscores":
            if app.back_rect.collidepoint(click_pos):
                app.state = "menu"
        elif self.exit.rect.collidepoint(click_pos):
            app.running = False
            app.state = False

    def handle_key(self, key):
        if key == "down":
            self.selected = (self.selected + 1) % len(self.buttons)
        elif key == "up":
            self.selected = (self.selected - 1) % len(self.buttons)
        elif key == "return":
                if self.selected == 0:
                    self.app.state = "game"
                # elif self.selected == 1:
                elif self.selected == 2:
                    self.app.state = "highscores"
                elif self.selected == 3:
                    self.app.running = False
                    self.app.state = False


class MazeView:
    def __init__(self, maze, cell_width, cell_height, color):
        self.surface = pygame.Surface((642, 637))
        self.color = color
        self.draw_maze(maze, cell_width, cell_height)

    def draw_line(self, x, y, dx, dy, size):
        if y == dy:
            for lx in range(dx - x):
                for i in range(size):
                    self.surface.set_at(
                        (x + lx + i, y + i), self.color
                    )
        if x == dx:
            for ly in range(dy - y):
                for i in range(size):
                    self.surface.set_at(
                        (x + i, y + ly + i), self.color
                    )

    def draw_maze(self, maze, cell_width, cell_height):
        thickness = Config.WALL_THICKNESS
        for y, row in enumerate(maze.maze):
            for x, cell in enumerate(row):
                cell_x = x * cell_width
                cell_y = y * cell_height

                left = round(cell_x)
                top = round(cell_y)
                right = round(cell_x + cell_width)
                bottom = round(cell_y + cell_height)

                if cell & 1:
                    self.draw_line(left, top, right, top, thickness)
                if cell & 2:
                    self.draw_line(right, top, right, bottom, thickness)
                if cell & 4:
                    self.draw_line(left, bottom, right, bottom, thickness)
                if cell & 8:
                    self.draw_line(left, top, left, bottom, thickness)


class GameScreen:
    KEYS = {"left": "W", "right": "E", "down": "S", "up": "N"}

    def __init__(self, app):
        self.app = app
        self.playing = True
        self.move = "E"
        self.maze_view = None
        self.player = None
        self.pac_speed = 30
        self.ghostes_s = 32
        self.lives = 3
        self.levle = 0
        self.levles = [(33, 33), ()]
        self.rows = Config.ROWS
        self.columns = Config.COLUMNS
        self.cell_width = Config.CELL_WIDTH
        self.cell_height = Config.CELL_HEIGHT
        self.ghostes_speed = 0
        self.start_ghostes = 1
        self.start_pac = 1
        self.game_over_img = self.app.assets.load("assets/game_over.png", (500, 200))
        self.game_over_game = self.app.assets.load("assets/game_over_game.png", (Config.WIDTH, Config.HEIGHT))
        self.game_over = False
        self.pause = False

    def run(self):
        self.playing = True
        self.setup()
        while self.playing:
            self.update()

    def setup(self):
        cell = (self.cell_width, self.cell_height)
        self.frames = {
            letter: [
                self.app.assets.load(f"assets/{letter}{number}.png", cell)
                for number in (1, 2, 3)
            ]
            for letter in "WENS"
        }
        self.pacman = {
            "E": self.frames["E"],
            "W": self.frames["W"],
            "N": self.frames["N"],
            "S": self.frames["S"],
        }

        self.red_img = self.app.assets.load("assets/ghost_1_.png", cell)
        self.pinky_img = self.app.assets.load("assets/ghost_2_.png", cell)
        self.inky_img = self.app.assets.load("assets/ghost_3_.png", cell)
        self.clyde_img = self.app.assets.load("assets/ghost_4_.png", cell)

        self.maze = MazeGenerator(size=(self.columns, self.rows))
        self.maze_view = MazeView(self.maze, self.cell_width, self.cell_height, Config.WALL_COLOR)
        self.app.back_rect.topleft = (33, 33)

        if self.rows % 2 != 0 and self.columns % 2 != 0:
            start_x = round((self.columns / 2) - 0.5)
            start_y = round((self.rows / 2) - 0.5)
        elif self.columns % 2 != 0:
            start_x = round((self.columns / 2) - 0.5)
            start_y = round((self.rows / 2) - 1)
        elif self.rows % 2 != 0:
            start_x = round((self.columns / 2) - 1)
            start_y = round((self.rows / 2) - 0.5)            
        else:
            start_x = round((self.columns / 2) - 1)
            start_y = round((self.rows / 2) - 1)

        red_ghost_x = 0
        red_ghost_y = 0

        pinky_x = self.columns - 1
        pinky_y = self.rows - 1

        inky_x = self.columns - 1
        inky_y = 0

        clyde_x = 0
        clyde_y = self.rows - 1

        self.player = Player(self.maze, start_x, start_y, "E")
        self.red_ghost = red(self.maze, (red_ghost_x, red_ghost_y))
        self.pinky = pinky(self.maze, (pinky_x, pinky_y))
        self.inky = inky(self.maze, (inky_x, inky_y))
        self.clyde = clyde(self.maze, (clyde_x, clyde_y))
        self.move = "E"
        self.start_time = time.perf_counter()

    def update(self):
        self.animate()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                key = pygame.key.name(event.key)
                if key == "r":
                    self.leave()
                elif key in self.KEYS:
                    self.move = self.KEYS[key]
                elif self.pac_speed != 15 and key == "1":
                    self.pac_speed = 15
                elif key == "1":
                    self.pac_speed = 30
                elif key == "[+]":
                    if self.levle != 10:
                        self.rows += 2
                        self.columns += 2
                        self.cell_width = Config.MAZE_WIDTH / self.rows
                        self.cell_height = Config.MAZE_HEIGHT / self.columns
                        self.levle += 1
                        self.setup()
                elif key == "[-]":
                    if self.levle > 0:
                        self.rows -= 2
                        self.columns -= 2
                        self.cell_width = Config.MAZE_WIDTH / self.rows
                        self.cell_height = Config.MAZE_HEIGHT / self.columns
                        self.levle -= 1
                        self.setup()
                elif key == "return" and self.game_over:
                    self.game_over = False
                elif key == "p":
                    self.pause = True
                # elif key == "p":
                #     while 

                print(key)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if self.app.back_rect.collidepoint(event.pos):
                    self.leave()
            elif event.type == pygame.QUIT:
                self.app.running = False
                self.game_over = False
                self.playing = False

    def leave(self):
        self.playing = False
        self.app.state = "menu"

    def is_hit(self, pac_x, pac_y, ghost_x, ghost_y):
        limit = 1 / 2
        same_row = ghost_y == pac_y and abs(ghost_x - pac_x) < limit
        same_col = ghost_x == pac_x and abs(ghost_y - pac_y) < limit
        return same_row or same_col

    def animate(self):
        if self.start_pac == 1:
            old_move = self.move
            self.handle_events()
            self.old_x = self.player.f_x
            self.old_y = self.player.f_y
            if not self.player.is_there_wall(self.move):
                self.move = old_move
            self.player.move(self.move)
            self.move_x = self.player.f_x - self.old_x
            self.move_y = self.player.f_y - self.old_y

        if self.start_ghostes == 1:
            self.start_ghostes = 0

            self.old_clyde_x = self.clyde.x
            self.old_clyde_y = self.clyde.y
            self.clyde.chase((self.player.f_x, self.player.f_y))
            self.move_clyde_x = self.clyde.x - self.old_clyde_x
            self.move_clyde_y = self.clyde.y - self.old_clyde_y

            self.old_pinky_x = self.pinky.x
            self.old_pinky_y = self.pinky.y
            self.pinky.chase(self.move, (self.player.f_x, self.player.f_y))
            self.move_pinky_x = self.pinky.x - self.old_pinky_x
            self.move_pinky_y = self.pinky.y - self.old_pinky_y

            self.old_inky_x = self.inky.x
            self.old_inky_y = self.inky.y
            self.inky.chase(self.move, (self.player.f_x, self.player.f_y))
            self.move_inky_x = self.inky.x - self.old_inky_x
            self.move_inky_y = self.inky.y - self.old_inky_y

            self.old_red_x = self.red_ghost.x
            self.old_red_y = self.red_ghost.y
            self.red_ghost.chase((self.player.f_x, self.player.f_y))
            self.move_red_x = self.red_ghost.x - self.old_red_x
            self.move_red_y = self.red_ghost.y - self.old_red_y

        frame = 0
        counter = 0
        grid_x = 0
        grid_y = 0
        red_ghost_x = 0
        red_ghost_y = 0
        for i in range(1, self.pac_speed):
            if self.move in ("W", "E"):
                grid_x = self.old_x + self.move_x * (i / self.pac_speed)
                grid_y = self.player.f_y
            else:
                grid_x = self.player.f_x
                grid_y = self.old_y + self.move_y * (i / self.pac_speed)

            if self.red_ghost.x == self.old_red_x:
                red_ghost_x = self.red_ghost.x
                red_ghost_y = self.old_red_y + self.move_red_y * (self.ghostes_speed / self.ghostes_s)
            else:
                red_ghost_y = self.red_ghost.y
                red_ghost_x = self.old_red_x + self.move_red_x * (self.ghostes_speed / self.ghostes_s)

            if self.pinky.x == self.old_pinky_x:
                pinky_x = self.pinky.x
                pinky_y = self.old_pinky_y + self.move_pinky_y * (self.ghostes_speed / self.ghostes_s)
            else:
                pinky_y = self.pinky.y
                pinky_x = self.old_pinky_x + self.move_pinky_x * (self.ghostes_speed / self.ghostes_s)

            if self.inky.x == self.old_inky_x:
                inky_x = self.inky.x
                inky_y = self.old_inky_y + self.move_inky_y * (self.ghostes_speed / self.ghostes_s)
            else:
                inky_y = self.inky.y
                inky_x = self.old_inky_x + self.move_inky_x * (self.ghostes_speed / self.ghostes_s)

            if self.clyde.x == self.old_clyde_x:
                clyde_x = self.clyde.x
                clyde_y = self.old_clyde_y + self.move_clyde_y * (self.ghostes_speed / self.ghostes_s)
            else:
                clyde_y = self.clyde.y
                clyde_x = self.old_clyde_x + self.move_clyde_x * (self.ghostes_speed / self.ghostes_s)

            if self.ghostes_speed == self.ghostes_s:
                self.ghostes_speed = 0
                
                self.old_clyde_x = self.clyde.x
                self.old_clyde_y = self.clyde.y
                self.clyde.chase((self.player.f_x, self.player.f_y))
                self.move_clyde_x = self.clyde.x - self.old_clyde_x
                self.move_clyde_y = self.clyde.y - self.old_clyde_y

                self.old_red_x = self.red_ghost.x
                self.old_red_y = self.red_ghost.y
                self.red_ghost.chase((self.player.f_x, self.player.f_y))
                self.move_red_x = self.red_ghost.x - self.old_red_x
                self.move_red_y = self.red_ghost.y - self.old_red_y

                self.old_pinky_x = self.pinky.x
                self.old_pinky_y = self.pinky.y
                self.pinky.chase(self.move, (self.player.f_x, self.player.f_y))
                self.move_pinky_x = self.pinky.x - self.old_pinky_x
                self.move_pinky_y = self.pinky.y - self.old_pinky_y

                self.old_inky_x = self.inky.x
                self.old_inky_y = self.inky.y
                self.inky.chase(self.move, (self.player.f_x, self.player.f_y))
                self.move_inky_x = self.inky.x - self.old_inky_x
                self.move_inky_y = self.inky.y - self.old_inky_y

            self.ghostes_speed += 1
            self.app.screen.blit(self.app.assets.game, (0, 0))
            self.app.screen.blit(self.maze_view.surface, (Config.MAZE_X, Config.MAZE_Y))
            self.draw(self.frames[self.move][frame], grid_x, grid_y)
            self.draw(self.red_img, red_ghost_x, red_ghost_y)
            self.draw(self.pinky_img, pinky_x, pinky_y)
            self.draw(self.inky_img, inky_x, inky_y)
            self.draw(self.clyde_img, clyde_x, clyde_y)

            time.sleep(0.006)
            pygame.display.flip()
            counter += 1
            if counter == 10:
                counter = 0
                frame = (frame + 1) % 3
            
            if self.is_hit(grid_x, grid_y, red_ghost_x, red_ghost_y) or self.is_hit(grid_x, grid_y, pinky_x, pinky_y) or self.is_hit(grid_x, grid_y, inky_x, inky_y) or self.is_hit(grid_x, grid_y, clyde_x, clyde_y):
                break

        if self.is_hit(grid_x, grid_y, red_ghost_x, red_ghost_y) or self.is_hit(grid_x, grid_y, pinky_x, pinky_y) or self.is_hit(grid_x, grid_y, inky_x, inky_y) or self.is_hit(grid_x, grid_y, clyde_x, clyde_y):
            self.game_over = True
            self.maze_view = MazeView(self.maze, self.cell_width, self.cell_height, (128, 128, 128))
            a = time.perf_counter()
            elapsed_time = str(int(a - self.start_time))
            while self.game_over:
                screen = self.app.screen
                screen.blit(self.game_over_game, (0, 0))
                self.app.screen.blit(self.maze_view.surface, (Config.MAZE_X, Config.MAZE_Y))
                self.draw(self.frames[self.move][frame], grid_x, grid_y)
                self.draw(self.red_img, red_ghost_x, red_ghost_y)
                self.draw(self.pinky_img, pinky_x, pinky_y)
                self.draw(self.inky_img, inky_x, inky_y)
                self.draw(self.clyde_img, clyde_x, clyde_y)
                screen.blit(self.game_over_img, (175, 400))
                self.handle_events()
                font = pygame.font.Font("assets/font.ttf", 30)

                text = font.render(str(self.lives), True, (255, 255, 255))
                time_ = font.render(elapsed_time, True, (255, 255, 255))
                levle = font.render(str(self.levle), True, (255, 255, 255))
                screen.blit(text, (655, 54))
                screen.blit(time_, (445, 54))
                screen.blit(levle, (255, 54))
                pygame.display.flip()
            self.setup()

        if self.pause == True:
            while self.pause:
                screen = self.app.screen
                screen.blit(self.app.assets.game, (0, 0))
                self.app.screen.blit(self.maze_view.surface, (Config.MAZE_X, Config.MAZE_Y))
                self.draw(self.frames[self.move][frame], grid_x, grid_y)
                self.draw(self.red_img, red_ghost_x, red_ghost_y)
                self.draw(self.pinky_img, pinky_x, pinky_y)
                self.draw(self.inky_img, inky_x, inky_y)
                self.draw(self.clyde_img, clyde_x, clyde_y)
                screen.blit(self.game_over_img, (175, 400))
                self.handle_events()
                font = pygame.font.Font("assets/font.ttf", 30)

                elapsed_time = str(int(time.perf_counter() - self.start_time))
                text = font.render(str(self.lives), True, (255, 255, 255))
                time_ = font.render(elapsed_time, True, (255, 255, 255))
                levle = font.render(str(self.levle), True, (255, 255, 255))
                screen.blit(text, (655, 54))
                screen.blit(time_, (445, 54))
                screen.blit(levle, (255, 54))
                pygame.display.flip()                



    def draw(self, image, grid_x, grid_y):
        screen = self.app.screen
        mouse_pos = pygame.mouse.get_pos()

        screen.blit(
            image,
            (
                Config.MAZE_X + self.cell_width * grid_x,
                Config.MAZE_Y + self.cell_height * grid_y,
            ),
        )
        font = pygame.font.Font("assets/font.ttf", 30)

        elapsed_time = str(int(time.perf_counter() - self.start_time))
        text = font.render(str(self.lives), True, (255, 255, 255))
        time_ = font.render(elapsed_time, True, (255, 255, 255))
        levle = font.render(str(self.levle), True, (255, 255, 255))
        if not self.game_over:
            screen.blit(text, (655, 54))
            screen.blit(time_, (445, 54))
            screen.blit(levle, (255, 54))
            screen.blit(self.app.back_image(mouse_pos), (-10, -10))
        # pygame.display.flip()
        # print(mouse_pos)


class HighscoresScreen:
    def __init__(self, app):
        self.app = app

    def update(self, mouse_pos):
        app = self.app
        app.back_rect.topleft = (405, 840)
        back_image = app.back_image(mouse_pos)

        for event in pygame.event.get():
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    if app.back_rect.collidepoint(event.pos):
                        app.state = "menu"
            elif event.type == pygame.QUIT:
                self.app.running = False

        app.screen.blit(app.assets.highscores, (0, 0))
        app.screen.blit(back_image, (363, 797))


class App:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((Config.WIDTH, Config.HEIGHT))
        self.assets = Assets()
        self.back_rect = pygame.Rect(33, 33, 67, 67)
        self.clock = pygame.time.Clock()
        self.state = "menu"
        self.running = True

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


if __name__ == "__main__":
    # try:
    #     App().run()
    # except BaseException as e:
    #     print(e)
    App().run()