import random


class Ghosts:
    DIRECTIONS = {
        "N": (0, -1, 1),
        "E": (1, 0, 2),
        "S": (0, 1, 4),
        "W": (-1, 0, 8)
    }

    def __init__(self, maze):
        self.maze = maze
        self.height = maze._height
        self.width = maze._width

    def _rebuilt_path(self, possible_paths, ghost_pos, pac_pos):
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

            for _, coordination in self.DIRECTIONS.items():
                x, y, wall = coordination
                new_x = g_x + x
                new_y = g_y + y
                new_cell = (new_x, new_y)

                if not (
                        0 <= g_x < self.width and
                        0 <= g_y < self.height):
                    continue

                if self.maze.maze[g_y][g_x] & wall:
                    continue

                if new_cell in visited:
                    continue

                visited.append(new_cell)
                possible_paths[new_cell] = current_cell
                queue.append(new_cell)

        return []

    def road_to_lobby(self, g_respawn):
        return self.bfs((self.x, self.y), g_respawn)

    def back_to_lobby(self, g_respawn):
        r_path = self.road_to_lobby(g_respawn)

        if len(r_path) > 1:
            self.x, self.y = r_path[1]
        return self.x, self.y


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

    def back_to_lobby(self, g_respawn):
        r_path = self.road_to_lobby(g_respawn)

        if len(r_path) > 1:
            self.x, self.y = r_path[1]
        return self.x, self.y


class pinky(Ghosts):
    def __init__(self, maze, position):
        super().__init__(maze)
        self.x, self.y = position

    def buffed_direction(self, pac_pos, coordination, number):
        direc_cell = (x*number for x in coordination)
        direc_x, direc_y, _ = direc_cell
        pac_x, pac_y = pac_pos
        return (pac_x + direc_x, pac_y + direc_y)

    def edited_pos(self, pac_pos, coordination):
        distance = 2

        while distance >= 0:
            pre_x, pre_y = self.buffed_direction(
                                                pac_pos,
                                                coordination,
                                                distance)
            if (
                0 <= pre_x < self.width and
                0 <= pre_y < self.height and
                self.maze.maze[pre_y][pre_x] != 15
                    ):
                return pre_x, pre_y
            distance -= 1

    def next_position(self, pac_pos, coordination):
        pre_pos = self.edited_pos(pac_pos, coordination)
        self.path = self.bfs(
            (self.x, self.y),
            pre_pos
        )

        if len(self.path) > 1:
            self.x, self.y = self.path[1]

        return self.x, self.y

    def chase(self, direction, pac_pos):
        coordination = self.DIRECTIONS[direction]
        self.next_position(pac_pos, coordination)

    def back_to_lobby(self, g_respawn):
        r_path = self.road_to_lobby(g_respawn)

        if len(r_path) > 1:
            self.x, self.y = r_path[1]
        return self.x, self.y


class inky(pinky):

    def reverse_direction(self, direction):
        opposite_direction = {
                                "N": "S",
                                "S": "N",
                                "E": "W",
                                "W": "E"
                                }
        return opposite_direction[direction]

    def chase(self, direction, pac_pos):
        rev_direction = self.reverse_direction(direction)
        coordination = self.DIRECTIONS[rev_direction]
        return self.next_position(pac_pos, coordination)

    def back_to_lobby(self, g_respawn):
        r_path = self.road_to_lobby(g_respawn)

        if len(r_path) > 1:
            self.x, self.y = r_path[1]
        return self.x, self.y


class clyde(Ghosts):
    NEAR = 4 ** 2
    FAR = 6 ** 2

    def __init__(self, maze, position):
        super().__init__(maze)
        self.x, self.y = position
        self.corner = position
        self.is_chasing = True

    def distance(self, position, pac_pos):
        pac_x, pac_y = pac_pos
        pos_x, pos_y = position
        return (
            (pos_x - pac_x) ** 2
            +
            (pos_y - pac_y) ** 2
        )

    def random_far_cell(self, pac_pos):
        cells = [
            (x, y)
            for y in range(self.height)
            for x in range(self.width)
            if self.maze.maze[y][x] != 15 and (x, y) != (self.x, self.y) and
            self.distance((self.x, self.y), (x, y)) > self.distance(
                (0, 0), (self.height // 2, self.height // 2)
                )
        ]
        far = [c for c in cells if self.distance(c, pac_pos) >= self.SAFE]
        if far:
            return random.choice(far)

    def chosen_target(self, pac_pos):
        distance = self.distance((self.x, self.y), pac_pos)

        if distance < self.NEAR:
            self.is_chasing = False
        elif distance > self.FAR:
            self.is_chasing = True

        if self.is_chasing:
            return pac_pos

        if self.distance(self.corner, pac_pos) <= self.NEAR:
            return self.random_far_cell(pac_pos)
        return self.random_far_cell(pac_pos)

    def chase(self, pac_pos):
        target = self.chosen_target(pac_pos)

        self.path = self.bfs((self.x, self.y), target)

        if len(self.path) > 1:
            self.x, self.y = self.path[1]

        return self.x, self.y


# class clyde(Ghosts):
#     NEAR = 4 ** 2
#     SAFE = 6 ** 2

#     def __init__(self, maze, position):
#         super().__init__(maze)
#         self.path = []
#         self.x, self.y = position
#         self.corner = position
#         self.is_scared = False
#         self.random_target = None

#     def distance(self, position, pac_pos):
#         pac_x, pac_y = pac_pos
#         pos_x, pos_y = position
#         return (pos_x - pac_x) ** 2 + (pos_y - pac_y) ** 2

#     def random_far_cell(self, pac_pos):
#         cells = [
#             (x, y)
#             for y in range(self.height)
#             for x in range(self.width)
#             if self.maze.maze[y][x] != 15 and (x, y) != (self.x, self.y) and
#             self.distance((self.x, self.y), (x, y)) > self.distance(
#                 (0, 0), (self.height // 2, self.height // 2)
#                 )
#         ]
#         far = [c for c in cells if self.distance(c, pac_pos) >= self.SAFE]
#         if far:
#             return random.choice(far)

#     def choose_target(self, pac_pos):
#         distance = self.distance((self.x, self.y), pac_pos)

#         if distance < self.NEAR:
#             self.is_scared = True
#         elif distance > self.SAFE:
#             self.is_scared = False

#         if not self.is_scared:
#             self.random_target = None
#             return pac_pos

#         if self.distance(self.corner, pac_pos) >= self.NEAR:
#             self.random_target = None
#             return self.corner

#         # corner is unsafe: keep one random target until reached or unsafe
#         if (
#             self.random_target is None
#             or self.random_target == (self.x, self.y)
#             or self.distance(self.random_target, pac_pos) < self.NEAR
#         ):
#             self.random_target = self.random_far_cell(pac_pos)
#         return self.random_target

#     def chase(self, pac_pos):
#         target = self.choose_target(pac_pos)
#         self.path = self.bfs((self.x, self.y), target)

#         if len(self.path) > 1:
#             self.x, self.y = self.path[1]
#         else:
#             self.random_target = None  # unreachable: pick another next turn

#         return self.x, self.y












































    # def chilling(self):
    #     import random
    #     while 1:
    #         r_x, r_y, wall = random.choice(self.DIRECTIONS.items())
    #         if 0 <= r_x < self.width and 0 <= r_y < self.height:
    #             if not self.maze.maze[r_y][r_x] & wall:
    #                 self.x, self.y = r_x, r_y