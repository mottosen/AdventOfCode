from pathlib import Path


class Part1:
    def __init__(self, input_file: Path):
        with open(input_file, "r") as f:
            self.input_data = f.readlines()

    def get_day_solution(self):
        square_counter = 0
        grid = self.input_data
        rows = len(grid)
        cols = len(grid[0])

        # line loop
        for r, line in enumerate(grid):
            # find anchor point
            for p1 in range(cols - 1):
                if line[p1] == "#":
                    # find pivot point
                    for p2 in range(p1 + 1, cols):
                        if line[p2] == "#":
                            s_diff = p2 - p1

                            # check for two other 'square points'
                            try:
                                if grid[r + s_diff][p1] == grid[r + s_diff][p2] == "#":
                                    square_counter += 1
                            except IndexError:
                                continue

        return square_counter
