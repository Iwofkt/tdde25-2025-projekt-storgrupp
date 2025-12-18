import math
from collections import deque
from typing import Deque, Optional

import pymunk
from game.entities import flag


MIN_ANGLE_DIF = math.radians(3)
SPRITE_OFFSET = math.pi / 2  # Justera efter sprite


def periodic_difference_of_angles(a: float, b: float) -> float:
    """Return the minimal signed difference between angles a and b."""
    diff = (a - b + math.pi) % (2 * math.pi) - math.pi
    return diff


class Ai:
    """
    AI‑styrning för tank: navigering mot ett mål (flagga eller startposition).
    """

    def __init__(
        self,
        tank,
        game_objects_list: list,
        tanks_list: list,
        space,
        current_map,
        boxes_list,
    ) -> None:
        self.tank = tank
        self.game_objects_list = game_objects_list
        self.tanks_list = tanks_list
        self.space = space
        self.current_map = current_map
        self.boxes_list = boxes_list

        self.flag: Optional[flag.Flag] = None
        self.max_x: int = current_map.width - 1
        self.max_y: int = current_map.height - 1

        self.path: Deque[pymunk.Vec2d] = deque()
        self.move_cycle = self._move_cycle_gen()
        self.update_grid_pos()

    def update_grid_pos(self) -> None:
        """
        Uppdatera grid‑position baserat på tankens nuvarande position.
        """
        self.grid_pos: pymunk.Vec2d = self.get_tile_of_position(self.tank.body.position)

    def decide(self) -> None:
        """Kör nästa steg i rörelsecykeln."""
        self.maybe_shoot()
        next(self.move_cycle)

    def _move_cycle_gen(self):
        """Generator för rörelse över tiles mot mål."""
        while True:
            if not self.path or (
                self.tank.flag
                and (self.path and self.path[-1] != self.get_target_tile())
            ):
                self.path = self._find_shortest_path()
            if not self.path:
                yield
                continue

            next_coord = self.path.popleft()
            target_pos = pymunk.Vec2d(next_coord.x + 0.5, next_coord.y + 0.5)

            # Huvudloop: gå mot nästa tile
            while True:
                tank_pos = self.tank.body.position
                distance_to_target = (target_pos - tank_pos).length

                if distance_to_target < 0.15:
                    # Tile nådd
                    if self.path:
                        next_coord = self.path.popleft()
                        target_pos = pymunk.Vec2d(
                            next_coord.x + 0.5, next_coord.y + 0.5
                        )
                        continue
                    else:
                        # Path klar — vänta
                        break

                # --- TURN TOWARD TARGET ---
                direction_vec = target_pos - tank_pos
                if direction_vec.length > 0.01:
                    target_angle = direction_vec.angle
                    current_angle = self.tank.body.angle + SPRITE_OFFSET
                    angle_diff = periodic_difference_of_angles(
                        target_angle, current_angle
                    )

                    if abs(angle_diff) > MIN_ANGLE_DIF:
                        self.tank.stop_moving()
                        # Vrid åt rätt håll
                        if angle_diff > 0:
                            self.tank.turn_right()
                        else:
                            self.tank.turn_left()

                        # Vänta tills riktningen är nära målet
                        while True:
                            tank_pos = self.tank.body.position
                            direction_vec = target_pos - tank_pos
                            target_angle = direction_vec.angle
                            current_angle = self.tank.body.angle + SPRITE_OFFSET
                            angle_diff = periodic_difference_of_angles(
                                target_angle, current_angle
                            )

                            if (
                                abs(angle_diff) <= MIN_ANGLE_DIF
                                or direction_vec.length <= 0.01
                            ):
                                break
                            yield

                        self.tank.stop_turning()

                # --- MOVE FORWARD ---
                self.tank.accelerate()
                prev_distance = distance_to_target
                while True:
                    yield
                    tank_pos = self.tank.body.position
                    distance_to_target = (target_pos - tank_pos).length
                    if distance_to_target < prev_distance:
                        prev_distance = distance_to_target
                    else:
                        break

            self.update_grid_pos()
            yield

    def maybe_shoot(self):  # Not done yet
        angle = self.tank.body.angle + SPRITE_OFFSET
        tank_pos = self.tank.body.position
        start_r = 0.6
        map_diag = max(self.current_map.width, self.current_map.height)
        end_r = map_diag * 2

        # Kartesisk produkt grejs
        start = pymunk.Vec2d(
            tank_pos.x + math.cos(angle) * start_r,
            tank_pos.y + math.sin(angle) * start_r,
        )
        end = pymunk.Vec2d(
            tank_pos.x + math.cos(angle) * end_r, tank_pos.y + math.sin(angle) * end_r
        )

        # Start pos, end pos, small radius (0), dont use filter so set is to shapefilter
        ray = self.space.segment_query_first(start, end, 0, pymunk.ShapeFilter())
        if ray is None or not hasattr(ray, "shape"):
            return

        target_obj = getattr(ray.shape, "parent", None)

        # Ignorera om inget finns eller sig själv
        if target_obj is None or target_obj is self.tank:
            return

        # Om ray träff är en tank i listan
        is_tank = target_obj in self.tanks_list

        is_destructible_box = []

        for boxes in self.boxes_list:
            if boxes.destructable:
                is_destructible_box.append(boxes)

        box = target_obj in is_destructible_box

        if is_tank or box:
            bullet = self.tank.shoot(self.space)

            # Om bullet faktiskt skjutis, lägg till i objects list
            if bullet is not None:
                self.game_objects_list.append(bullet)

    def _find_shortest_path(self) -> Deque[pymunk.Vec2d]:
        """
        Bredd‑först‑sökning för att hitta kortast väg i tile‑grid från nuvarande till mål.
        """
        start = self.grid_posa
        target = self.get_target_tile()
        queue: Deque[tuple[pymunk.Vec2d, list[pymunk.Vec2d]]] = deque(
            [(start, [start])]
        )
        visited: set = set()
        visited.add(start.int_tuple)

        while queue:
            current, path = queue.popleft()
            if current == target:
                return deque(path)
            for neighbor in self.get_tile_neighbors(current):
                if neighbor.int_tuple not in visited:
                    visited.add(neighbor.int_tuple)
                    queue.append((neighbor, path + [neighbor]))
        # Om ingen väg — returnera bara nuvarande start
        return deque([start])

    def get_target_tile(self) -> pymunk.Vec2d:
        """
        Returnerar tile‑koordinat för mål beroende på om tanken bär flagga.
        Mål: start_position om med flagga, annars flaggans tile.
        """
        if self.tank.flag:
            x, y = self.tank.start_position
        else:
            flag_obj = self._get_flag()
            if flag_obj is None:
                # Inget mål — återvänd current position
                return self.grid_pos
            x, y = flag_obj.x, flag_obj.y
        return pymunk.Vec2d(int(x), int(y))

    def _get_flag(self) -> Optional[flag.Flag]:
        """Hitta och cache-a referens till flag‑objektet i game_objects_list."""
        if self.flag is None:
            for obj in self.game_objects_list:
                if isinstance(obj, flag.Flag):
                    self.flag = obj
                    break
        return self.flag

    def get_tile_of_position(self, position: pymunk.Vec2d) -> pymunk.Vec2d:
        """Returnerar tile‑index (pymunk.Vec2d) för en given position."""
        return pymunk.Vec2d(int(position.x), int(position.y))

    def get_tile_neighbors(self, coord_vec: pymunk.Vec2d) -> list[pymunk.Vec2d]:
        """Returnerar tillgängliga grannar (tiles) för given tile‑koordinat."""
        deltas = [
            pymunk.Vec2d(0, 1),
            pymunk.Vec2d(1, 0),
            pymunk.Vec2d(0, -1),
            pymunk.Vec2d(-1, 0),
        ]
        neighbors: list[pymunk.Vec2d] = []
        for delta in deltas:
            neighbor = coord_vec + delta
            if self._filter_tile_neighbor(neighbor):
                neighbors.append(neighbor)
        return neighbors

    def _filter_tile_neighbor(self, coord: pymunk.Vec2d) -> bool:
        """Kontrollerar om tile ligger inom kartan och är gångbar (boxAt == 0)."""
        x, y = int(coord.x), int(coord.y)
        if 0 <= x <= self.max_x and 0 <= y <= self.max_y:
            return (
                self.current_map.boxAt(x, y) == 0 or self.current_map.boxAt(x, y) == 2
            )
        return False

    def reset(self):
        """Reset AI after tank death or respawn."""
        self.flag = None  # recache flag if needed
        self.path.clear()  # clear old path
        self.update_grid_pos()  # update position
        self.move_cycle = self._move_cycle_gen()  # NEW generator
