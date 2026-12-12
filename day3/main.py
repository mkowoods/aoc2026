"""

# basic ideas

# 1
# 1. given 2 points you can determine the other 2 points for the 2 possible squares that could be generated
#  (1 square in the postiive y direct and the other square in the negative y direction)

# 2
# Another simplification is that 
# you only need to consider points on a single axis e.g. the x-axis and within the axis you just need to consider them as groups
# e.g. all points lying one line than the next

# 3
# you can use a set to easily check if a candidate square is valid by checking the points


python main.py input.txt

"""

import argparse
from collections import defaultdict

def generate_square_from_segment(pta: tuple[int, int], ptb: tuple[int, int]) -> tuple[set]:

    xa, ya = pta
    xb, yb = ptb

    # assert xa == xb, 'this assume xa == xb'
    dx: int = xa - xb

    dy: int = ya - yb

    pta1 = (xa - dy, ya + dx)
    ptb1 = (xb - dy , yb + dx)

    pta2 = (xa + dy, ya - dx)
    ptb2 = (xb + dy, yb - dx)

    square1 = {pta, ptb, pta1, ptb1}

    square2 = {pta, ptb, pta2, ptb2}

    assert len(square2) == 4 and len(square1) == 4, 'just doing some basic checking'
    return square1, square2




if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument("fname")
    args = parser.parse_args()

    point_set = set()
    squares = set()
    squares_grid_aligned = set()

    rows: dict[int, list[tuple]] = defaultdict(list)

    with open(args.fname) as f:
        for x, line in enumerate(f.readlines()):
            line = line.strip()
            for y, char in enumerate(line):
                if char == "#":
                    point_set.add((x,y))
    
    for pt in point_set:
        x, _ = pt
        rows[x].append(pt)

    # for row in rows.values():
    #     print(row)
    #     N = len(row)

    row = list(point_set)
    N = len(row)
    for i in range(N - 1):
        for j in range(i+1, N):
            pta, ptb = row[i], row[j]
            is_grid_aligned = (pta[0] == ptb[0])

            sq1, sq2 = generate_square_from_segment(pta=pta, ptb=ptb)

            if sq1.issubset(point_set):
                squares.add( tuple(sorted(list(sq1))) )
                if is_grid_aligned:
                    squares_grid_aligned.add( tuple(sorted(list(sq1))) )

            if sq2.issubset(point_set):
                squares.add( tuple(sorted(list(sq2))) )
                if is_grid_aligned:
                    squares_grid_aligned.add( tuple(sorted(list(sq2))) )

    print('answer1: ', len(squares_grid_aligned))
    print('answer2: ', len(squares))
    