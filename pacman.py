import time

import pygame
import random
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

    LEN_GUMS = 100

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
        self.ghostes_s = 60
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

        self.continue_butt = pygame.Rect(296, 387, 268, 98)
        self.back_paus_butt = pygame.Rect(296, 513, 268, 98)

    def run(self):
        self.playing = True
        self.setup()
        while self.playing:
            self.app.clock.tick(60)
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
        self.continue_img = self.app.assets.load("assets/continue.png", (300, 125))
        self.continue_hover_img = self.app.assets.load("assets/continue_hover.png", (300, 125))        
        self.back_pause_img = self.app.assets.load("assets/back_pause.png", (300, 125))
        self.back_pause_hover_img = self.app.assets.load("assets/back_pause_hover.png", (300, 125))
        self.pause_img = self.app.assets.load("assets/pause.png", (400, 400))
        self.super_gum_img = self.app.assets.load("assets/super_gum.png", cell)
        self.gum_img = self.app.assets.load("assets/gum.png", cell)
        self.gums = []
        self.eaten_gums = 0

        self.maze = MazeGenerator(size=(self.columns, self.rows))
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
        self.super_gums_pos = [(0, 0), (self.columns - 1, self.rows - 1), (self.columns - 1, 0), (0, self.rows - 1)]
        cells_pos = [(xx, yy) for yy, row in enumerate(self.maze.maze) for xx, _ in enumerate(row) if  self.maze.maze[yy][xx] < 15]
        random.shuffle(cells_pos)
        self.gums_pos = [cells_pos.pop(0) for _ in range(Config.LEN_GUMS)] 
        
    def update(self):
        self.animate()

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                key = pygame.key.name(event.key)
                if not self.game_over and not self.pause:
                    if key in self.KEYS:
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
                if key == "return":
                    self.game_over = False
                elif key == "p":
                        self.pause = True
                elif key == "r":
                    self.leave()

                # print(key)
            elif event.type == pygame.MOUSEBUTTONDOWN and not self.game_over:
                if self.app.back_rect.collidepoint(event.pos):
                    self.leave()
            elif event.type == pygame.QUIT:
                self.app.running = False
                self.game_over = False
                self.playing = False
            # print(pygame.mouse.get_pos())

    def pausee(self, mouse_pos):
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                key = pygame.key.name(event.key)
                if key in ["up", "down"] :
                    self.selected = abs(self.selected - 1)
                elif key == "p":
                    self.pause = False
                elif key == "return":
                    if self.selected == 0:
                        self.pause = False

                    else:
                        self.leave()
                        self.pause = False 
            if self.continue_butt.collidepoint(mouse_pos):
                self.selected = 0
            elif self.back_paus_butt.collidepoint(mouse_pos):
                self.selected = 1

            if event.type == pygame.MOUSEBUTTONDOWN:
                if self.continue_butt.collidepoint(mouse_pos):
                    self.pause = False
                    self.setup()                    
                elif self.back_paus_butt.collidepoint(mouse_pos):
                    self.leave()
        if self.selected == 0:
            back = self.back_pause_img
            cont_inue = self.continue_hover_img
        else:
            back = self.back_pause_hover_img
            cont_inue = self.continue_img                        

        self.app.screen.blit(back, (280, 500))
        self.app.screen.blit(cont_inue , (280, 375))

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

        self.gums.append((self.old_x, self.old_y))
        self.app.screen.blit(self.app.assets.game, (0, 0))
        self.maze_view = MazeView(self.maze, self.cell_width, self.cell_height, (128, 128, 128))
        for xx, yy in self.super_gums_pos:
            if (xx, yy) not in self.gums:
                self.eaten_gums = 1
                self.maze_view.surface.blit(self.super_gum_img,
                                            ( 
                                                self.cell_width * xx,
                                                self.cell_height * yy
                                                )
                                                )

        for xx, yy in self.gums_pos:
            if (xx, yy) not in self.gums and self.maze.maze[yy][xx] < 15:

                self.eaten_gums = 1
                self.maze_view.surface.blit(self.gum_img,
                                            ( 
                                                self.cell_width * xx,
                                                self.cell_height * yy
                                                )
                                                )

        font = pygame.font.Font("assets/font.ttf", 30)

        elapsed_time = str(int(time.perf_counter() - self.start_time))
        text = font.render(str(self.lives), True, (255, 255, 255))
        time_ = font.render(elapsed_time, True, (255, 255, 255))
        levle = font.render(str(self.levle), True, (255, 255, 255))
        self.app.screen.blit(text, (655, 54))
        self.app.screen.blit(time_, (445, 54))
        self.app.screen.blit(levle, (255, 54))
# self.gums_pos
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
            self.app.screen.blit(self.maze_view.surface, (Config.MAZE_X, Config.MAZE_Y))
            self.draw(self.frames[self.move][frame], grid_x, grid_y)
            self.draw(self.red_img, red_ghost_x, red_ghost_y)
            self.draw(self.pinky_img, pinky_x, pinky_y)
            self.draw(self.inky_img, inky_x, inky_y)
            self.draw(self.clyde_img, clyde_x, clyde_y)

            time.sleep(0.009)
            pygame.display.flip()
            counter += 1
            if counter == 10:
                counter = 0
                frame = (frame + 1) % 3

            if self.is_hit(grid_x, grid_y, red_ghost_x, red_ghost_y) or self.is_hit(grid_x, grid_y, pinky_x, pinky_y) or self.is_hit(grid_x, grid_y, inky_x, inky_y) or self.is_hit(grid_x, grid_y, clyde_x, clyde_y):
                break

        if self.eaten_gums == 0:
            self.rows += 2
            self.columns += 2
            self.cell_width = Config.MAZE_WIDTH / self.rows
            self.cell_height = Config.MAZE_HEIGHT / self.columns
            self.levle += 1
            self.setup()
        self.eaten_gums = 0

        if self.is_hit(grid_x, grid_y, red_ghost_x, red_ghost_y) or self.is_hit(grid_x, grid_y, pinky_x, pinky_y) or self.is_hit(grid_x, grid_y, inky_x, inky_y) or self.is_hit(grid_x, grid_y, clyde_x, clyde_y):
            self.game_over = True
            elapsed_time = str(int(time.perf_counter() - self.start_time))
            while self.game_over and self.playing:
                self.app.clock.tick(60)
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
            pause_time = time.perf_counter() - self.start_time
            elapsed_time = str(int(pause_time))
            self.selected = 0        
            while self.pause and self.playing:
                self.app.clock.tick(60)
                screen = self.app.screen
                screen.blit(self.app.assets.game, (0, 0))
                self.app.screen.blit(self.maze_view.surface, (Config.MAZE_X, Config.MAZE_Y))
                self.draw(self.frames[self.move][frame], grid_x, grid_y)
                self.draw(self.red_img, red_ghost_x, red_ghost_y)
                self.draw(self.pinky_img, pinky_x, pinky_y)
                self.draw(self.inky_img, inky_x, inky_y)
                self.draw(self.clyde_img, clyde_x, clyde_y)
                screen.blit(self.pause_img, (225, 300))
                font = pygame.font.Font("assets/font.ttf", 30)

                text = font.render(str(self.lives), True, (255, 255, 255))
                time_ = font.render(elapsed_time, True, (255, 255, 255))
                levle = font.render(str(self.levle), True, (255, 255, 255))
                screen.blit(text, (655, 54))
                screen.blit(time_, (445, 54))
                screen.blit(levle, (255, 54))
                self.pausee(pygame.mouse.get_pos())
                pygame.display.flip()

            self.start_time = time.perf_counter() - pause_time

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
        if not self.game_over and not self.pause:
            screen.blit(self.app.back_image(mouse_pos), (-10, -10))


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