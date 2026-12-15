numbers = list(range(1000))

def square_with_loop(values):
    squares = []
    for value in values:
        squares.append(value * value)
    return squares

import timeit

print(timeit.timeit(
    "[value * value for value in numbers]",
    globals=globals(),
    number=1000,
))