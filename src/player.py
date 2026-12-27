class Player:
    DIRECTIONS = {
        "N": (0, -1, 1),
        "E": (1, 0, 2),
        "S": (0, 1, 4),
        "W": (-1, 0, 8)
    }

    def __init__(self, maze,x ,y ,direction=None):
        self.maze = maze
        self.height = maze._height
        self.width = maze._width

        self.f_x = x
        self.f_y = y

        # self.f_x, self.f_y = self.get_position()

        self.direction = direction

    # def get_position(self):
    #     while self.maze.maze[self.i_y][self.i_x] == 15:
    #         self.i_x -= 1
    #         self.i_y -= 1
    #     return self.i_x, self.i_y

    def is_there_wall(self, direction):
        check_direction = self.DIRECTIONS[direction]
        _, _, wall = check_direction
        if self.maze.maze[self.f_y][self.f_x] & wall:
            return False
        else:
            return True

    def can_move(self, direction=None):
        if direction is not None:
            if direction in self.DIRECTIONS:
                self.direction = self.DIRECTIONS[direction]

        if self.direction is None:
            return False

        x, y, wall = self.direction

        if self.maze.maze[self.f_y][self.f_x] & wall:
            return False

        return True

    def move(self, direction=None):
        if self.can_move(direction):
            x, y, _ = self.direction
            self.f_x += x
            self.f_y += y
            return True
        else:
            return False
