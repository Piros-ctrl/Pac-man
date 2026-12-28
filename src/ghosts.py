class Ghosts:
    DIRECTIONS = [
        (0, -1, 1),
        (1, 0, 2),
        (0, 1, 4),
        (-1, 0, 8)
    ]

    def __init__(self, maze):
        self.maze = maze
        self.height = maze._height
        self.width = maze._width

    def _rebuilt_path(possible_paths, ghost_pos, pac_pos):
        path = []
        current = pac_pos
        while ghost_pos != current:
            path.append(current)
            if current not in possible_paths:
                return []
            current = possible_paths[current]
        path.append(ghost_pos)
        path.reverse()
        return path

    def bfs(self, ghost_pos, pac_pos):
        queue = [ghost_pos]

        possible_paths = {}
        visited = [ghost_pos]

        while queue:
            g_x, g_y = queue.pop(0)
            current_cell = (g_x, g_y)

            if (g_x, g_y) == pac_pos:
                return self._rebuilt_path(
                                        possible_paths,
                                        ghost_pos,
                                        pac_pos
                                    )

            for x, y, wall in self.DIRECTIONS:
                new_x = g_x + x
                new_y = g_y + y
                new_cell = (new_x, new_y)

                if not (
                    0 <= g_x < self.width and
                    0 <= g_y < self.height ):
                    continue

                if self.maze.maze[g_y][g_x] & wall:
                    continue

                if new_cell in visited:
                    continue

                visited.append(new_cell)
                possible_paths[new_cell] = current_cell
                queue.append(new_cell)

        return []


class blinky(Ghosts):
    def __init__(self, maze, position):
        super().__init__(maze)
        self.path = []
        self.x, self.y = position

    def chase(self, pac_pos):
        self.path = self.bfs(
            (self.x, self.y),
            pac_pos
        )

        if len(self.path) > 1:
            self.x, self.y = self.path[1]

        return self.x, self.y

    def road_to_lobby(self):
        return self.bfs((self.x, self.y), (0, 0))

    def back_to_lobby(self):
        r_path = self.road_to_lobby()

        if len(r_path) > 1:
            self.x, self.y = r_path[1]
        return self.x, self.y


class pinky(Ghosts):
    def __init__(self, maze, position):
        super().__init__(maze)
        self.x, self.y = position

    def chase(self, directoin):
        pass
