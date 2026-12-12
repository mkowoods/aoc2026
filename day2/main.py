import argparse
from collections import Counter


if __name__ == "__main__":
    """
    example command...
    python main.py vbgyor
    """

    parser = argparse.ArgumentParser()
    parser.add_argument('program')
    args = parser.parse_args()


    waypoints = "roygbv"

    wp_idx = {c:i for i, c in enumerate(waypoints)}

    def wp_dist(from_wp: str, to_wp: str):
        dist = wp_idx[to_wp] - wp_idx[from_wp]
        if dist < 1:
            return len(waypoints) + dist
        return dist

    # store the distance into a pairwise looup table for caching..
    # distance_lookup_table: dict[tuple[str], int] = {(f,t): wp_dist(f, t) for f in waypoints for t in waypoints}

    total_distance = 0
    current_waypoint = 'r'

    for next_waypoint in args.program:
        dist = wp_dist(current_waypoint, next_waypoint)
        total_distance += dist
        current_waypoint = next_waypoint

    print(f'answer1: {total_distance}')


    # TODO: for part 2
    # pre computer a pair wise distance matrix (it's just going throught the waypoints counter clockwis from the current way point)
    # so for: 
    #    r -> [r, v, b, g, y, o]
    #    o -> [o, r, v, b, g, y]
    # the store a look a table for each 

    # print(distance_lookup_table)

    # step 1: create a data structure such that for each waypoint it store the ordered list of which next waypoint would be furtherst away

    furthest_waypoint_lookup: dict[str, list] = {}

    for c in waypoints:
        furthest_waypoint_lookup[c] = sorted([(d, wp_dist(c, d)) for d in waypoints], key= lambda x : x[1], reverse=True)

    print("waypoint furthest distance to next..")
    for c in waypoints:
        print(c, furthest_waypoint_lookup[c])


    # step 2: convert the program to a counter with each waypoint remaining

    ctr = Counter(args.program)
    print(ctr)

    # step 3 program loop, starting at 'r' loop through it's list of furthest points and check the counter. 
    # if the point is > 0 then
    # - update the distance
    # - udpate the next waypoint
    # - decrement the counter

    total_distance = 0
    current_waypoint = 'r'

    # loop once per element in the prgram
    for _ in range(len(args.program)):
        # print(total_distance, current_waypoint, ctr)
        for fwp, dist in furthest_waypoint_lookup[current_waypoint]:
            if ctr[fwp] > 0:
                total_distance += dist
                current_waypoint = fwp
                ctr[fwp] -= 1
                break

    print('debug ctr should be all 0s', ctr)
    print(f'Ans2: {total_distance}')
