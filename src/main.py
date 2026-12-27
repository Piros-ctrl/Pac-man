import curses
import time
from wheell.mazegenerator import MazeGenerator
from src.player import Player


def draw_maze(stdscr, maze, player):
    for y, row in enumerate(maze.maze):
        for x, cell in enumerate(row):
            sy = y * 2
            sx = x * 4

            if sy + 2 >= curses.LINES or sx + 3 >= curses.COLS:
                continue

            char = "P" if (x, y) == (player.f_x, player.f_y) else " "

            stdscr.addstr(sy + 1, sx + 2, char)

            if cell & 1:
                stdscr.addstr(sy, sx + 1, "---")

            if cell & 2:
                stdscr.addstr(sy + 1, sx + 3, "|")

            if cell & 4:
                stdscr.addstr(sy + 2, sx + 1, "---")

            if cell & 8:
                stdscr.addstr(sy + 1, sx, "|")

def main(stdscr):
    maze = MazeGenerator(size=(20, 20))
    player = Player(maze)

    curses.curs_set(0)
    stdscr.keypad(True)
    stdscr.timeout(100)

    directions = {
        curses.KEY_UP: "N",
        curses.KEY_RIGHT: "E",
        curses.KEY_DOWN: "S",
        curses.KEY_LEFT: "W"
    }

    last_move = time.monotonic()

    while True:
        key = stdscr.getch()

        if key == ord("b"):
            break

        if key in directions:
            if key not in directions:
                pass
            if not player.is_there_wall(directions[key]):
                player.move(directions[key])
                last_move = time.monotonic()

        elif player.direction is not None:
            if time.monotonic() - last_move >= 0.2:
                player.move()
                last_move = time.monotonic()

        stdscr.clear()
        draw_maze(stdscr, maze, player)
        stdscr.refresh()


if __name__ == "__main__":
    curses.wrapper(main)
