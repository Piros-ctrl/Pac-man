class Player:
    DIRECTIONS = {
        "N": (0, -1, 1),
        "E": (1, 0, 2),
        "S": (0, 1, 4),
        "W": (-1, 0, 8)
    }

    def __init__(self, maze, direction=None):
        self.maze = maze
        self.height = maze._height
        self.width = maze._width

        self.x = self.width // 2
        self.y = self.height // 2

        # Find the nearest cell with an open passage
        if self.maze.maze[self.y][self.x] == 15:
            self.x, self.y = self.find_open_cell()

        self.direction = direction

    def find_open_cell(self):
        center_x = self.width // 2
        center_y = self.height // 2

        for distance in range(max(self.width, self.height)):
            for y in range(self.height):
                for x in range(self.width):
                    if abs(x - center_x) + abs(y - center_y) == distance:
                        if self.maze.maze[y][x] != 15:
                            return x, y

        return center_x, center_y

    def move(self, direction=None):
        if direction in self.DIRECTIONS:
            self.direction = direction

        if self.direction is None:
            return False

        dx, dy, wall = self.DIRECTIONS[self.direction]

        next_x = self.x + dx
        next_y = self.y + dy

        if not (0 <= next_x < self.width and
                0 <= next_y < self.height):
            self.direction = None
            return False

        if self.maze.maze[self.y][self.x] & wall:
            self.direction = None
            return False

        self.x = next_x
        self.y = next_y

        return True
