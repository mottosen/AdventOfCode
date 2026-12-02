from pathlib import Path
import functools


class Part2:
    def __init__(self, input_file: Path):
        with open(input_file, "r") as f:
            self.input_data = f.readlines()

    def _next_waypoint(self, cur_waypoint):
        match cur_waypoint:
            case "r":
                return "o"
            case "o":
                return "y"
            case "y":
                return "g"
            case "g":
                return "b"
            case "b":
                return "v"
            case "v":
                return "r"

    def _map_waypoint(self, waypoint):
        match waypoint:
            case "r":
                return 6
            case "v":
                return 5
            case "y":
                return 2
            case "b":
                return 4
            case "g":
                return 3
            case "o":
                return 1
            case _:
                return 0

    def get_day_solution(self):
        def cmp_waypoints(w1, w2):
            return self._map_waypoint(w2) - self._map_waypoint(w1)

        program = sorted(self.input_data[0], key=functools.cmp_to_key(cmp_waypoints))
        step_counter = 0
        cur_waypoint = "r"

        for instruction in program:
            if instruction == "\n":
                break

            while True:
                cur_waypoint = self._next_waypoint(cur_waypoint)
                step_counter += 1

                if cur_waypoint == instruction:
                    break

        return step_counter
