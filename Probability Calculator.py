#** start of main.py **

import copy
import random
from collections import Counter

class Hat:
    def __init__(self, **balls):
        self.contents = []
        for color, count in balls.items():
            self.contents.extend([color] * count)

    def draw(self, num_balls):
        if num_balls >= len(self.contents):
            drawn = self.contents.copy()
            self.contents.clear()
            return drawn

        drawn = random.sample(self.contents, num_balls)
        # Remove those drawn balls from the hat
        for color in drawn:
            self.contents.remove(color)
        return drawn


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    success_count = 0

    for _ in range(num_experiments):
        # Copy hat so each trial starts fresh
        hat_copy = copy.deepcopy(hat)
        drawn = hat_copy.draw(num_balls_drawn)
        drawn_counts = Counter(drawn)

        # Check if drawn has at least expected count for each color
        success = True
        for color, needed in expected_balls.items():
            if drawn_counts[color] < needed:
                success = False
                break

        if success:
            success_count += 1

    return success_count / num_experiments
#Example
hat = Hat(blue=5, red=4, green=2)
prob = experiment(
    hat=hat,
    expected_balls={'red': 1, 'green': 2},
    num_balls_drawn=4,
    num_experiments=2000
)
print(prob)




#** end of main.py **

