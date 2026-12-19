# Решение

def game(x, moves, to):
    if x >= 313:
        return moves % 2 == to % 2
    if moves == to:
        return 0
    h = [game(x + 2, moves + 1, to),
         game(x + 3, moves + 1, to),
         game(x * 2, moves + 1, to)]

    return any(h)

def game2(x, moves, to):
    if x >= 313:
        return moves % 2 == to % 2
    if moves == to:
        return 0
    h = [game2(x + 2, moves + 1, to),
         game2(x + 3, moves + 1, to),
         game2(x * 2, moves + 1, to)]

    return any(h) if (moves + 1) % 2 == to % 2 else all(h)

print(sum([s for s in range(1, 313) if game2(s, 0, 4) and not game2(s, 0, 2)]))

answer = 301

#

from tests.conftest import result_register
if answer is not Ellipsis:
    print(result_register(21, 2101, answer, '34ed066df378efacc9b924ec161e7639'))