print_cost = {"|": 2,
              "-": 3,
              "F": 5,
              "7": 7,
              "L": 11,
              "J": 13,
              ".": 0,
              "#": 0}

levels = {}
vars = {}


def print_mat(mat):
    for row in mat:
        print("".join(row))


def save_mat(mat):
    with open("9_start_simplified", "w") as f:
        for row in mat:
            f.write("".join(row) + "\n")

def count_dots(mat):
    count = 0
    for row in mat:
        count += row.count(".")
    return count


def simplify(grid):
    changes = 0
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] == ".":
                candidate = []
                up = False
                maybe_up = False
                down = False
                maybe_down = False
                left = False
                maybe_left = False
                right = False
                maybe_right = False
                # we check all surrounding tiles
                if row - 1 >= 0:
                    # above exists
                    up_char = grid[row - 1][col]
                    if up_char == "|" or up_char == "F" or up_char == "7":
                        up = True
                        maybe_up = True
                    elif up_char == ".":
                        maybe_up = True
                if row + 1 < len(grid):
                    # down exists
                    down_char = grid[row + 1][col]
                    if down_char == "|" or down_char == "L" or down_char == "J":
                        down = True
                        maybe_down = True
                    elif down_char == ".":
                        maybe_down = True
                if col - 1 >= 0:
                    left_char = grid[row][col - 1]
                    if left_char == "-" or left_char == "L" or left_char == "F":
                        left = True
                        maybe_left = True
                    elif left_char == ".":
                        maybe_left = True
                if col + 1 < len(grid[row]):
                    right_char = grid[row][col + 1]
                    if right_char == "-" or right_char == "7" or right_char == "J":
                        right = True
                        maybe_right = True
                    elif right_char == ".":
                        maybe_right = True

                if up and down:
                    candidate.append("|")
                if left and right:
                    candidate.append("-")
                if up and left:
                    candidate.append("J")
                if up and right:
                    candidate.append("L")
                if down and left:
                    candidate.append("7")
                if down and right:
                    candidate.append("F")

                if len(candidate) == 0:
                    # this happens when there are no traces that connects existing traces so we include broken traces
                    # this operation is well-defined because every time dir is true maybe_dir is true
                    if maybe_up and maybe_down:
                        candidate.append("|")
                    if maybe_left and maybe_right:
                        candidate.append("-")
                    if maybe_up and maybe_left:
                        candidate.append("J")
                    if maybe_up and maybe_right:
                        candidate.append("L")
                    if maybe_down and maybe_left:
                        candidate.append("7")
                    if maybe_down and maybe_right:
                        candidate.append("F")
                if len(candidate) == 1:
                    grid[row][col] = candidate[0]
                    changes += 1
    return changes

def calculate_cost(grid):
    total_cost = 0
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            total_cost += print_cost[grid[row][col]] * (1 + col * 1000 + row)
    return total_cost

"""
char_grid = []
for line in open("9"):
    char_grid.append([c for c in line[:-1]])
changes = 1
while changes > 0:
    changes = simplify(char_grid)

print_mat(char_grid)
print()

print(count_dots(char_grid))
save_mat(char_grid)
"""