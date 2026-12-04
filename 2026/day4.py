import re

from lib.input import get_input

lines = get_input(2026, 4).splitlines()
CODES = "roygbv"


def find_match(code: str) -> int:
    alphabet = set(code.replace("?", "")) or CODES[0]
    regex = re.compile(code.replace("?", "."))
    matching = set()

    def seek(word=""):
        if len(word) > len(code):
            return

        word_try = (word * 10)[: len(code)]  # repeat word and crop to length of code
        if regex.match(word_try):
            matching.add(word)

        for char in alphabet:
            seek(word + char)

    start = code.index("?") if "?" in code else 0
    seek(code[:start])  # avoid bruteforcing first caracters when they are already known
    return min(matching, key=lambda x: len(x))


def part1():
    res = 0
    for code in lines:
        res += len(find_match(code))
    return res


def part2():
    code = "".join(lines)
    # happy running! I might take some 6^20'000 iterations (10^15'563)
    return len(find_match(code))
