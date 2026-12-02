from pathlib import Path


class Part1:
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

    def get_day_solution(self):
        program = self.input_data[0]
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
