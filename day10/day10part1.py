
def tuple_add(a,b):
    return a[0]+b[0], a[1]+b[1]

def print_mat(mat):
    for row in mat:
        print("".join(row))

def visit(grid, location, visited):
    new_front = []
    for dir in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
        next_loc = tuple_add(location, dir)
        if not grid[next_loc[0]][next_loc[1]] == "#" and next_loc not in visited:
            visited.add(next_loc)
            new_front.append(next_loc)
    return new_front

def bfs(grid, starts):
    shortest_paths = []
    for start in starts:
        solved = False
        path_len = -1
        front = [start]
        visited = set()
        visited.add(start)
        while True:
            path_len += 1
            new_front = []
            for next_loc in front:
                if grid[next_loc[0]][next_loc[1]] == "S":
                    shortest_paths.append(path_len)
                    solved = True
                    break
                new_front += visit(grid, next_loc, visited)
            front = new_front
            if solved:
                break
    return shortest_paths


grids = open("10").read().split("\n\n")
prod = 1
for grid in grids:
    if grid:
        char_grid = []
        for line in grid.split("\n"):
            char_grid.append([c for c in line])
        starts = []
        for row_i in range(len(char_grid)):
            for col_i in range(len(char_grid[0])):
                if char_grid[row_i][col_i] == "@":
                    starts.append((row_i, col_i))
        time = sum(bfs(char_grid, starts))
        prod *= time

print(prod)