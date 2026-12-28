from collections import deque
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
        self.visited = []

    @staticmethod
    def _rebuilt_path(possible_paths, ghost_pos, pac_pos):
        path = [pac_pos]
        while path[-1] != ghost_pos:
            path.append(possible_paths[path[-1]])
        path.reverse()
        return path

    def bfs(self, ghost_pos, pac_pos):
        queue = deque([ghost_pos])
        visited = {ghost_pos}   # jdida f kol bahth
        possible_paths = {}

        while queue:
            current = queue.popleft()
            if current == pac_pos:
                return self._rebuilt_path(possible_paths, ghost_pos, pac_pos)

            g_x, g_y = current
            for x, y, wall in self.DIRECTIONS:
                new_x, new_y = g_x + x, g_y + y
                new_cell = (new_x, new_y)

                if (
                    0 <= new_x < self.width and
                    0 <= new_y < self.height and
                    new_cell not in visited and
                    not self.maze.maze[g_y][g_x] & wall
                ):
                    visited.add(new_cell)
                    possible_paths[new_cell] = current
                    queue.append(new_cell)

        return []


class red(Ghosts):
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