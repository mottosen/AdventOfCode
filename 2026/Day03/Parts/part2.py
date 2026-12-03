from pathlib import Path


class Part2:
    def __init__(self, input_file: Path):
        with open(input_file, "r") as f:
            self.input_data = f.readlines()

    def get_day_solution(self):
        square_counter = 0
        grid = self.input_data
        rows = len(grid)
        cols = len(grid[0])

        # line loop
        for r1, line in enumerate(grid):
            # find anchor point
            for p1 in range(cols - 1):
                if line[p1] == "#":
                    # find pivot point
                    for r2 in range(r1, rows):
                        for p2 in range(p1 + 1, cols):
                            if ((r2 > r1) or (p2 > p1)) and (grid[r2][p2] == "#"):
                                r_diff = r2 - r1
                                p_diff = p2 - p1

                                # check for two other 'square points'
                                p3_r, p3_c = r1 + p_diff, p1 - r_diff
                                p4_r, p4_c = r2 + p_diff, p2 - r_diff

                                if (0 <= p3_r <= p4_r and p3_r <= p4_r < rows) and (
                                    0 <= p3_c <= p4_c and p3_c <= p4_c < cols
                                ):
                                    if grid[p3_r][p3_c] == grid[p4_r][p4_c] == "#":
                                        square_counter += 1

        return square_counter
