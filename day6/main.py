# basic ideas
# so a center point will have 4 edges, the corners (2) and the outer edges (3) will all have less than 4
# for a larger grid there are many points with 4 edges, so just knowing that property isnt sufficient
# But i can detect edges! 
#  - So the first idea is to keep removing the edges (nodes with less than 4 adjacent nodes) one pass 
#     after another, then the last point remaining will have to be the center
# create and adjaceny matrix and the run a while loop to prune it

import argparse
from collections import defaultdict
import copy


def problem_1_prune_to_center(adjacency_matrix: dict[str, set]) -> str:

    adjacency_matrix = copy.deepcopy(adjacency_matrix)

    while len(adjacency_matrix) > 1:
        # this can all be optimized with lookup tables, but lets brute force first
        outer_nodes = set()
        for k,v in adjacency_matrix.items():
            if len(v) < 4:
                outer_nodes.add(k)
        for k in outer_nodes:
            adjacency_matrix.pop(k)
        for k,v in adjacency_matrix.items():
            adjacency_matrix[k] = v.difference(outer_nodes)
    return list(adjacency_matrix.keys())[0]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('fname')
    args = parser.parse_args()

    adjacency_matrix = defaultdict(set)

    with open(args.fname) as f:
        for line in f.readlines():
            line = line.strip()
            i, b = line.split("-")
            os = b.split(",")

            adjacency_matrix[i].update(os)
            for o in os:
                adjacency_matrix[o].add(i)
 
 

    print('problem1', problem_1_prune_to_center(adjacency_matrix=adjacency_matrix))
            