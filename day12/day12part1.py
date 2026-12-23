import heapq
width = 19
half_width = width // 2

dirs = {"up": (0, half_width),
        "down": (width-1, half_width),
        "left": (half_width, 0),
        "right": (half_width, width-1)}
dirs_key = {
    (0, half_width): "up",
    (width-1, half_width): "down",
    (half_width, 0): "left",
    (half_width, width-1): "right",
}


def tuple_add(a,b):
    return a[0]+b[0], a[1]+b[1]


def visit_bfs(grid, location, visited):
    new_front = []
    for dir in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        next_loc = tuple_add(location, dir)
        if 0 <= next_loc[0] < len(grid) and 0 <= next_loc[1] < len(grid[0]):
            if not grid[next_loc[0]][next_loc[1]] == "#" and next_loc not in visited:
                visited.add(next_loc)
                new_front.append(next_loc)
    return new_front


def bfs(grid, start):
    cost_paths = [-1] * 4
    path_len = 0
    front = [start]
    visited = set()
    visited.add(start)
    while front:
        path_len += 1
        new_front = []
        for next_loc in front:
            new_front += visit_bfs(grid, next_loc, visited)
        front = new_front
        for x in front:
            if x in dirs_key:
                if dirs_key[x] == "up":
                    cost_paths[0] = path_len + 1
                elif dirs_key[x] == "down":
                    cost_paths[1] = path_len + 1
                elif dirs_key[x] == "left":
                    cost_paths[2] = path_len + 1
                else:  # "right"
                    cost_paths[3] = path_len + 1
    return cost_paths


def visit_a_star(location_entry_item, costs, visited):
    """
        this function should take in a location that is valid
    """

    new_front_items = []
    entries = (1, 0, 3, 2)
    pathlen, (location, entry) = location_entry_item
    index = 0
    for dir in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        if costs[entry][index] >= 0:
            next_loc = tuple_add(location, dir)
            if (next_loc, entries[index]) not in visited:
                new_front_items.append((pathlen + costs[entry][index], (next_loc, entries[index])))

        index += 1
    return new_front_items


    """
    exit locations 
    dirs = {"up": (0, half_width),
        "down": (width-1, half_width),
        "left": (half_width, 0),
        "right": (half_width, width-1)}
    """

def a_star(grid, start, entry, costs):
    # now we have the distances from every node to nearest shelter
    cost_paths = [-1] * 4  # [u, d, l, r]
    prio_fronts = [(0, (start, entry))]
    # each entry of prio_fronts should be of the form (pathlen, (loc, entry))
    visited = set()
    while prio_fronts:
        curr = heapq.heappop(prio_fronts)
        plen, (l, e) = curr
        # we check that the new location is not out of bounds
        if l[0] < 0 or l[0] >= width or l[1] < 0 or l[1] >= width:
            if l == (-1, half_width):
                cost_paths[0] = plen
            elif l == (width, half_width):
                cost_paths[1] = plen
            elif l == (half_width, -1):
                cost_paths[2] = plen
            elif l == (half_width, width):
                cost_paths[3] = plen
            continue
        # we check that the new location is one of the exits

        if curr[1] not in visited:
            curr_char = grid[curr[1][0][0]][curr[1][0][1]]
            visited.add(curr[1])
            new_front = visit_a_star(curr, costs[curr_char], visited)
            for i in new_front:
                heapq.heappush(prio_fronts, i)
    return cost_paths


def main():
    rooms = {}
    costs = {}
    # b[entry][exit] = cost or -1 if unreachable


    room_split = open("12").read().split("\n\n\n")
    for room in room_split:
        item_split = room.split("\n\n")
        key = item_split[0].strip().split(" ")[1][1:-2]
        rooms[key] = {
            "recursive": [x for x in item_split[1].split("\n")],
            "mundane": [x for x in item_split[2].split("\n")]
        }
        char_grid = rooms[key]["mundane"]
        costs[key] = []
        for d in dirs:
            costs[key].append(bfs(char_grid, dirs[d]))


    for level in range(9):
        new_costs = {}
        for room_key in rooms:
            new_costs[room_key] = []
            index = 0
            for d in dirs:
                new_costs[room_key].append(a_star(rooms[room_key]["recursive"], dirs[d], index, costs))
                index += 1
        costs = new_costs
    print(costs["T"][2])


main()
