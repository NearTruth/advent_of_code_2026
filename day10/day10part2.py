import heapq


def tuple_add(a,b):
    return a[0]+b[0], a[1]+b[1]

def print_mat(mat):
    for row in mat:
        print("".join(row))

def visit_bfs(grid, location, visited):
    new_front = []
    for dir in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        next_loc = tuple_add(location, dir)
        if not grid[next_loc[0]][next_loc[1]] == "#" and next_loc not in visited:
            visited.add(next_loc)
            new_front.append(next_loc)
    return new_front

def bfs(grid, distances, starts):
    shortest_paths = []
    for start in starts:
        path_len = -1
        front = [start]
        visited = set()
        visited.add(start)
        distances[start[0]][start[1]] = 0
        while front:
            path_len += 1
            new_front = []
            for next_loc in front:
                new_front += visit_bfs(grid, next_loc, visited)
            front = new_front
            for loc in front:
                distances[loc[0]][loc[1]] = path_len + 1
    return shortest_paths

def visit_a_star(grid, distances, location_item, visited):
    new_front_items = []
    print(location_item)
    for dir in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        next_locs = []
        for loc in location_item[1]:
            next_loc = tuple_add(loc, dir)
            if grid[next_loc[0]][next_loc[1]] == "#":
                next_locs.append(loc)
            else:
                next_locs.append(next_loc)
        next_locs = tuple(next_locs)
        if next_locs not in visited:
            heuristic = (max(distances[s[0]][s[1]] for s in next_locs) + location_item[2] + 1)
            new_front_items.append((heuristic, tuple(next_locs), location_item[2] + 1))
    return new_front_items

def a_star(grid, distances, shelters, starts):
    bfs(grid, distances, shelters)
    # now we have the distances from every node to nearest shelter
    prio_fronts = [(max(distances[s[0]][s[1]] for s in starts), starts, 0)]
    # each entry of prio_fronts should be of the form (g(n) + h(n), (locs of each robot), path_len)
    visited = set()
    while True:
        curr = heapq.heappop(prio_fronts)
        if curr[1] not in visited:
            visited.add(curr[1])
            if all((grid[s[0]][s[1]] == "S" for s in curr[1])):
                return curr
            new_front = visit_a_star(grid, distances, curr, visited)
            for i in new_front:
                heapq.heappush(prio_fronts, i)



def count_dots(mat):
    count = 0
    for row in mat:
        count += row.count(".")
    return count

def main():
    grids = open("10").read().split("\n\n")
    prod = 1
    for grid in grids:
        if grid:
            distance_from_shelter = []
            char_grid = []
            for line in grid.split("\n"):
                char_grid.append([c for c in line])
                distance_from_shelter.append([-1]*len(char_grid[0]))
            shelters = []
            starts = []
            for row_i in range(len(char_grid)):
                for col_i in range(len(char_grid[0])):
                    if char_grid[row_i][col_i] == "S":
                        shelters.append((row_i, col_i))
                    elif char_grid[row_i][col_i] == "@":
                        starts.append((row_i, col_i))
            starts = tuple(starts)
            shelters = tuple(shelters)
            # solution

            out = a_star(char_grid, distance_from_shelter, shelters, starts)
            prod *= out[2]

            for row in distance_from_shelter:
                print(row)
            print()
            print(count_dots(char_grid))
    print(prod)

def test():
    grids = open("10").read().split("\n\n")
    grid = grids[0]
    distance_from_shelter = []
    char_grid = []
    for line in grid.split("\n"):
        char_grid.append([c for c in line])
        distance_from_shelter.append([-1] * len(char_grid[0]))
    shelters = []
    starts = []
    for row_i in range(len(char_grid)):
        for col_i in range(len(char_grid[0])):
            if char_grid[row_i][col_i] == "S":
                shelters.append((row_i, col_i))
            elif char_grid[row_i][col_i] == "@":
                starts.append((row_i, col_i))
    bfs(char_grid, distance_from_shelter, shelters)
    for row in distance_from_shelter:
        print(row)
    print()
    print(visit_a_star(char_grid, distance_from_shelter, (0, starts, 0), set()))



main()