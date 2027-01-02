from .config import Config
from .assets import Assets
import pygame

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
    def __init__(self, maze, cell_width, cell_height):
        self.surface = pygame.Surface((642, 637))
        self.draw_maze(maze, cell_width, cell_height)

    def draw_line(self, x, y, dx, dy, size):
        if y == dy:
            for lx in range(dx - x):
                for i in range(size):
                    self.surface.set_at(
                        (x + lx + i, y + i), Config.WALL_COLOR
                    )
        if x == dx:
            for ly in range(dy - y):
                for i in range(size):
                    self.surface.set_at(
                        (x + i, y + ly + i), Config.WALL_COLOR
                    )
    def draw_square(self, x, y, dx, dy):
        for sx in range(dx - x):
            for sy in range(dy - y):
                self.surface.set_at((x + sx, y + sy), Config.WALL_COLOR)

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

                if maze.maze[y][x] == 15:
                    self.draw_square(left, top, right, bottom)