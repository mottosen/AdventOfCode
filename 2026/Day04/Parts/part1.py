from pathlib import Path


class Part1:
    def __init__(self, input_file: Path):
        with open(input_file, "r") as f:
            self.input_data = f.readlines()

    def _extract_pattern(self, barcode):
        b_len = len(barcode)
        pattern_res = []

        # checking each pattern size
        for p_len in range(1, b_len + 1):
            p_fail = False
            pattern = list(barcode[:p_len])

            # match pattern across barcode windows
            for i in range(0, b_len, p_len):
                # check pattern matches current window
                for j, p_ref in enumerate(pattern):
                    try:
                        # this index can be out of range
                        p_match = barcode[i + j]

                        if p_ref == "?":
                            # update pattern with candidate for ?
                            if p_match == "?":
                                continue
                            else:
                                pattern[j] = p_match
                        else:
                            # fail if we don't match pattern
                            if p_match == "?":
                                continue
                            elif p_ref != p_match:
                                p_fail = True
                                break
                    except IndexError:
                        break

                if p_fail:
                    break

            if not p_fail:
                pattern_res = pattern
                break

        return pattern_res

    def get_day_solution(self):
        res = 0

        for line in self.input_data:
            pattern = self._extract_pattern(line[:-1])
            res += len(pattern)

        return res
