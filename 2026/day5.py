from functools import cache
from itertools import product

from lib.input import get_input

lines = get_input(2026, 5).strip()


class Button:
    def __init__(self, content: str) -> None:
        self.content = content
        self.a = None
        self.b = None
        self.method = None

        if content is None:
            self.method = lambda x: x  # no press
        elif content == "bksp":
            self.method = self.bksp
        elif content == "oct":
            self.method = self.octal
        elif "->" in content:
            self.a, self.b = tuple(map(int, content.split("->")))
            self.method = self.replaces
        elif content.startswith("/"):
            self.a = int(content.replace("/", ""))
            self.method = self.divides
        elif content.startswith("*"):
            self.a = int(content.replace("*", ""))
            self.method = self.multiplies
        else:
            self.a = int(content)
            self.method = self.appends

    def press(self, microwave) -> int:
        res = self.method(microwave)
        if res > 9999:  # p2: max 4 digits
            return microwave
        return res

    def appends(self, microwave) -> int:
        return int(str(microwave) + str(self.a))

    def multiplies(self, microwave) -> int:
        return microwave * self.a

    def divides(self, microwave) -> int:
        return microwave // self.a

    def replaces(self, microwave) -> int:
        return int(str(microwave).replace(str(self.a), str(self.b)))

    def octal(self, microwave) -> int:
        return int(oct(microwave)[2:])

    def bksp(self, microwave) -> int:
        return int(str(microwave)[:-1] or "0")


BUTTONS: list[Button] = []
for btn in lines.split(" "):
    BUTTONS.append(Button(btn.strip("[]")))


def part1():
    known_values = set()
    for i in range(0, 3 + 1):
        for combination in product(BUTTONS, repeat=i):
            microwave = 0
            for btn in combination:
                microwave = btn.press(microwave)
            known_values.add(microwave)

    return sum(known_values)


@cache
def press(value: int, button: Button) -> int:
    return button.press(value)


def part2():
    known_values = {0}
    while True:
        values_copy = known_values.copy()
        for btn in BUTTONS:
            for val in known_values.copy():
                known_values.add(btn.press(val))
        if sum(known_values) == sum(values_copy):
            break
    return sum(known_values)
