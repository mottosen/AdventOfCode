from pathlib import Path
from functools import reduce


class Part2:
    def __init__(self, input_file: Path):
        with open(input_file, "r") as f:
            self.input_data = f.readlines()

    def get_day_solution(self):
        # count the unique elements
        counts = {}
        for line in self.input_data:
            cur = int(line.strip("\n"))
            counts[cur] = counts.get(cur, 0) + 1

        # get list of elements, sorted by frequency
        sorted_list = sorted(counts.items(), key=lambda e: e[1], reverse=True)

        # compute product of three least common items
        res = reduce(lambda acc, e: acc * e[0], sorted_list[-3:], 1)

        return res
