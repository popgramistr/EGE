# Решение

def game(x, moves, to):
    if x >= 313:
        return moves % 2 == to % 2
    if moves == to:
        return 0
    h = [game(x + 2, moves + 1, to),
         game(x + 3, moves + 1, to),
         game(x * 2, moves + 1, to)]

    return any(h) if (moves + 1) % 2 == to % 2 else all(h)

print([s for s in range(1, 313) if not game(s, 0, 1) and game(s, 0,2)])

answer = 311

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(19, 1901, answer, '9dfcd5e558dfa04aaf37f137a1d9d3e5'))