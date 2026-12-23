from day9 import *
import os
variables = {}
colours = {}  # each item includes (list of nodes, list of ends, list of prevs)
node_colouring = []
stack = []
print_cost = {"|": 2,
              "-": 3,
              "F": 5,
              "7": 7,
              "L": 11,
              "J": 13,
              ".": 0,
              "#": 0}

def tuple_add(a, b):
    return a[0] + b[0], a[1] + b[1]


def find_ends():  # hardcoded slop
    return (0, 0), (1, 0)

def get_next(grid, curr, prev, curr_level):
    current_char = grid[curr[0]][curr[1]]
    if current_char == ".":
        if curr_level <= variables[curr[0]][curr[1]][2]:
            current_char = variables[curr[0]][curr[1]][0]
    if current_char == "|":
        if tuple_add(prev, (1, 0)) == curr:
            return tuple_add(curr, (1, 0))
        else:
            return tuple_add(curr, (-1, 0))
    elif current_char == "-":
        if tuple_add(prev, (0, 1)) == curr:
            return tuple_add(curr, (0, 1))
        else:
            return tuple_add(curr, (0, -1))
    elif current_char == "F":
        if tuple_add(prev, (0, -1)) == curr:
            return tuple_add(curr, (1, 0))
        else:
            return tuple_add(curr, (0, 1))
    elif current_char == "7":
        if tuple_add(prev, (0, 1)) == curr:
            return tuple_add(curr, (1, 0))
        else:
            return tuple_add(curr, (0, -1))
    elif current_char == "L":
        if tuple_add(prev, (0, -1)) == curr:
            return tuple_add(curr, (-1, 0))
        else:
            return tuple_add(curr, (0, 1))
    elif current_char == "J":
        if tuple_add(prev, (0, 1)) == curr:
            return tuple_add(curr, (-1, 0))
        else:
            return tuple_add(curr, (0, -1))
    return -2, -2

def collect_vars(grid):
    row_count = 0
    for row in grid:
        column_count = 0
        variables[row_count] = {}
        for col in row:
            if col == ".":
                variables[row_count][column_count] = [".", -1, -1]  # variables [current_char, index, antecedent_level]
            column_count += 1
        row_count += 1

def get_options(grid, curr, prev):
    row = curr[0]
    col = curr[1]
    if grid[row][col] == ".":
        in_dir = [False, False, False, False]  # up, down, left, right
        if tuple_add(prev, (0, 1)) == curr:
            in_dir[2] = True
        elif tuple_add(prev, (0, -1)) == curr:
            in_dir[3] = True
        elif tuple_add(prev, (1, 0)) == curr:
            in_dir[0] = True
        elif tuple_add(prev, (-1, 0)) == curr:
            in_dir[1] = True

        candidate = []
        out_dir = [False, False, False, False]
        maybe_out_dir = [False, False, False, False]
        if row - 1 >= 0:
            # above exists
            up_char = grid[row - 1][col]
            if up_char == "." and -1 < variables[row - 1][col][2] <= len(stack):
                up_char = variables[row - 1][col][0]
            if up_char == "|" or up_char == "F" or up_char == "7":
                out_dir[0] = True
            elif up_char == ".":
                maybe_out_dir[0] = True
        if row + 1 < len(grid):
            # down exists
            down_char = grid[row + 1][col]
            if down_char == "." and -1 < variables[row + 1][col][2] <= len(stack):
                down_char = variables[row + 1][col][0]
            if down_char == "|" or down_char == "L" or down_char == "J":
                out_dir[1] = True
            elif down_char == ".":
                maybe_out_dir[1] = True
        if col - 1 >= 0:
            # left
            left_char = grid[row][col - 1]
            if left_char == "." and -1 < variables[row][col - 1][2] <= len(stack):
                left_char = variables[row][col - 1][0]
            if left_char == "-" or left_char == "L" or left_char == "F":
                out_dir[2] = True
            elif left_char == ".":
                maybe_out_dir[2] = True
        if col + 1 < len(grid[row]):
            # right
            right_char = grid[row][col + 1]
            if right_char == "." and -1 < variables[row][col + 1][2] <= len(stack):
                right_char = variables[row][col + 1][0]
            if right_char == "-" or right_char == "7" or right_char == "J":
                out_dir[3] = True
            elif right_char == ".":
                maybe_out_dir[3] = True

        if (in_dir[0] and out_dir[1]) or (in_dir[1] and out_dir[0]):
            candidate.append("|")
        if (in_dir[2] and out_dir[3]) or (in_dir[3] and out_dir[2]):
            candidate.append("-")
        if (in_dir[0] and out_dir[2]) or (in_dir[2] and out_dir[0]):
            candidate.append("J")
        if (in_dir[0] and out_dir[3]) or (in_dir[3] and out_dir[0]):
            candidate.append("L")
        if (in_dir[1] and out_dir[2]) or (in_dir[2] and out_dir[1]):
            candidate.append("7")
        if (in_dir[1] and out_dir[3]) or (in_dir[3] and out_dir[1]):
            candidate.append("F")

        if len(candidate) == 0:
            # this happens when there are no traces that connects existing traces so we include broken traces
            # this operation is well-defined because every time dir is true maybe_dir is true
            if (in_dir[0] and maybe_out_dir[1]) or (in_dir[1] and maybe_out_dir[0]):
                candidate.append("|")
            if (in_dir[2] and maybe_out_dir[3]) or (in_dir[3] and maybe_out_dir[2]):
                candidate.append("-")
            if (in_dir[0] and maybe_out_dir[2]) or (in_dir[2] and maybe_out_dir[0]):
                candidate.append("J")
            if (in_dir[0] and maybe_out_dir[3]) or (in_dir[3] and maybe_out_dir[0]):
                candidate.append("L")
            if (in_dir[1] and maybe_out_dir[2]) or (in_dir[2] and maybe_out_dir[1]):
                candidate.append("7")
            if (in_dir[1] and maybe_out_dir[3]) or (in_dir[3] and maybe_out_dir[1]):
                candidate.append("F")

        return candidate
    return []

def find_next_decision_point(grid, curr, prev, start):
    path = []
    next = get_next(grid, curr, prev, len(stack))
    prev = curr
    curr = next
    while (grid[curr[0]][curr[1]] != "."):
        next = get_next(grid, curr, prev, len(stack))
        prev = curr
        curr = next
        if curr == start:
            return path, curr, prev, []

    options = get_options(grid, curr, prev)
    while len(options) == 1:
        variables[curr[0]][curr[1]][0] = options[0]
        variables[curr[0]][curr[1]][2] = len(stack)
        path.append(curr)
        next = get_next(grid, curr, prev, len(stack))
        prev = curr
        curr = next
        if curr == start:
            return path, curr, prev, []

        while (grid[curr[0]][curr[1]] != "."):
            next = get_next(grid, curr, prev, len(stack))
            prev = curr
            curr = next
            if curr == start:
                return path, curr, prev, []
        options = get_options(grid, curr, prev)
    return path, curr, prev, options

def push_stack(var_location, decision_index, decisions, path, prev):
    stack.append([var_location, decision_index, decisions, path, prev])

def pop_stack():
    item = stack.pop()
    for p in item[3]:
        variables[p[0]][p[1]][2] = -1
    variables[item[0][0]][item[0][1]][2] = -1
    return item

def print_path(grid, stack):
    disp = []
    for row in grid:
        r = []
        for _ in row:
            r.append(".")
        disp.append(r)
    for item in stack:
        disp[item[0][0]][item[0][1]] = item[2][item[1]]
        for elem in item[3]:
            disp[elem[0]][elem[1]]= variables[elem[0]][elem[1]][0]
    # print(disp)
    print_mat(disp)
    print(stack[-1])
    print()

def init_colours(grid):
    row_count = 0
    for row in grid:
        node_colouring.append([-1] * len(row))
        row_count += 1

def colour_component(grid, start, colour: int):
    choices = []
    if grid[start[0]][start[1]] != "." and grid[start[0]][start[1]] != "#":
        colours[colour] = ([], [], [])
        colours[colour][0].append(start)
        node_colouring[start[0]][start[1]] = colour
        current_char = grid[start[0]][start[1]]
        if current_char == "|":
            choices.append(tuple_add(start, (1, 0)))
            choices.append(tuple_add(start, (-1, 0)))
        elif current_char == "-":
            choices.append(tuple_add(start, (0, 1)))
            choices.append(tuple_add(start, (0, -1)))
        elif current_char == "F":
            choices.append(tuple_add(start, (0, 1)))
            choices.append(tuple_add(start, (1, 0)))
        elif current_char == "7":
            choices.append(tuple_add(start, (0, -1)))
            choices.append(tuple_add(start, (1, 0)))
        elif current_char == "L":
            choices.append(tuple_add(start, (0, 1)))
            choices.append(tuple_add(start, (-1, 0)))
        elif current_char == "J":
            choices.append(tuple_add(start, (0, -1)))
            choices.append(tuple_add(start, (-1, 0)))

    for choice in choices:
        curr = choice
        prev = start
        while (grid[curr[0]][curr[1]] != "."):
            colours[colour][0].append(curr)
            node_colouring[curr[0]][curr[1]] = colour
            next = get_next(grid, curr, prev, len(stack))
            prev = curr
            curr = next
        colours[colour][1].append(curr)
        colours[colour][2].append(prev)
    return colour + 1


def colour_all(grid):
    colour_index = 0
    for row_i in range(len(grid)):
        for col_i in range(len(grid[0])):
            if node_colouring[row_i][col_i] == -1 and grid[row_i][col_i] != "." and grid[row_i][col_i] != "#":
                colour_index = colour_component(grid, (row_i, col_i), colour_index)


def join_colours(from_colour, to_colour, from_loc, to_loc):
    from_colour_item = colours[from_colour]
    from_colour_ends = from_colour_item[1]
    from_colour_prevs = from_colour_item[2]
    from_colour_ends.remove(to_loc)
    from_colour_prevs.remove(from_loc)

    to_colour_item = colours[to_colour]
    to_colour_ends = to_colour_item[1]
    to_colour_prevs = to_colour_item[2]
    to_colour_ends.remove(from_loc)
    to_colour_prevs.remove(to_loc)

    from_colour_ends.append(to_colour_ends[0])
    from_colour_prevs.append(to_colour_prevs[0])

    for l in to_colour_item[0]:
        from_colour_item[0].append(l)
        node_colouring[l[0]][l[1]] = from_colour

    return to_colour


def expand_components(grid):
    changes = 0
    to_delete = set()
    for colour in colours:
        if colour in to_delete:
            continue
        start1 = colours[colour][1][0]
        prev1 = colours[colour][2][0]
        start2 = colours[colour][1][1]
        prev2 = colours[colour][2][1]
        options1 = get_options(grid, start1, prev1)
        candidates1 = []
        if len(options1) == 1:
            candidates1.append(options1[0])
        else:
            for op in options1:
                grid[start1[0]][start1[1]] = op
                path, next, prev, _ = find_next_decision_point(grid, start1, prev1, prev2)
                for p in path:
                    variables[p[0]][p[1]][2] = -1
                if next != prev2:
                    candidates1.append(op)
            grid[start1[0]][start1[1]] = "."

        if len(candidates1) == 1:
            changes += 1
            grid[start1[0]][start1[1]] = candidates1[0]
            curr = get_next(grid, start1, prev1, 0)
            prev = start1
            colours[colour][0].append(prev)
            colours[colour][1][0] = curr
            colours[colour][2][0] = prev
            node_colouring[prev[0]][prev[1]] = colour
            if node_colouring[curr[0]][curr[1]] != -1:
                to_delete.add(join_colours(colour, node_colouring[curr[0]][curr[1]], prev, curr))
                continue

        options2 = get_options(grid, start2, prev2)
        candidates2 = []
        if len(options2) == 1:
            candidates2.append(options2[0])
        else:
            for op in options2:
                grid[start2[0]][start2[1]] = op
                path, next, prev, _ = find_next_decision_point(grid, start2, prev2, prev1)
                for p in path:
                    variables[p[0]][p[1]][2] = -1
                if next != prev1:
                    candidates2.append(op)
            grid[start2[0]][start2[1]] = "."
        if len(candidates2) == 1:
            changes += 1
            grid[start2[0]][start2[1]] = candidates2[0]
            curr = get_next(grid, start2, prev2, 0)
            prev = start2
            colours[colour][0].append(prev)
            colours[colour][1][1] = curr
            colours[colour][2][1] = prev
            node_colouring[prev[0]][prev[1]] = colour
            if node_colouring[curr[0]][curr[1]] != -1:
                to_delete.add(join_colours(colour, node_colouring[curr[0]][curr[1]], prev, curr))
    for colour in to_delete:
        del colours[colour]
    return changes


def save_mat(mat):
    with open("9_start_simplified_coloured", "w") as f:
        for row in mat:
            f.write("".join(row) + "\n")


def test_colouring():
    char_grid = []
    for line in open("9_start_simplified"):
        char_grid.append([c for c in line[:-1]])
    collect_vars(char_grid)
    init_colours(char_grid)
    colour_all(char_grid)
    changes = 1
    while changes > 0:
        changes = expand_components(char_grid)
        simplify(char_grid)
        print(changes)
    print("simplified")
    print(count_dots(char_grid))
    save_mat(char_grid)



def main():
    char_grid = []
    for line in open("9_start_simplified_coloured"):
        char_grid.append([c for c in line[:-1]])
    collect_vars(char_grid)
    print(count_dots(char_grid))
    start = (0, 0)

    curr = (0, 0)
    prev = (1, 0)
    path, next_decision_point, prev_decision_point, options = find_next_decision_point(char_grid, curr, prev, start)
    prev = prev_decision_point
    curr = next_decision_point
    push_stack(curr, 0, options, [], prev)
    variables[curr[0]][curr[1]][2] = len(stack)
    variables[curr[0]][curr[1]][0] = options[0]

    # works but is too slow!
    while True:
        path, next_decision_point, prev_decision_point, options = find_next_decision_point(char_grid, curr, prev, start)
        # os.system('cls' if os.name == 'nt' else 'clear')
        # print_path(char_grid, stack)
        if options:
            # add path to current stack frame
            stack[-1][3] = path
            prev = prev_decision_point
            curr = next_decision_point
            push_stack(curr, 0, options, [], prev)
            variables[curr[0]][curr[1]][2] = len(stack)
            variables[curr[0]][curr[1]][0] = options[0]
        else:
            if next_decision_point == start:
                solution = True
                for row_key in variables:
                    for col_key in variables[row_key]:
                        if variables[row_key][col_key][0] == "." or variables[row_key][col_key][2] > len(stack) or variables[row_key][col_key][2] == -1:
                            solution = False
                            break
                    if not solution:
                        break
                if solution:
                    print(solution)
                    for row_key in variables:
                        for col_key in variables[row_key]:
                            char_grid[row_key][col_key] = variables[row_key][col_key][0]
                    break

            # reject this branch
            stack[-1][3] = path
            item = pop_stack()
            while True:
                if item[1] + 1 < len(item[2]):
                    push_stack(item[0], item[1]+1, item[2], [], item[4])
                    curr = item[0]
                    prev = item[4]
                    variables[curr[0]][curr[1]][0] = item[2][item[1]+1]
                    variables[curr[0]][curr[1]][2] = len(stack)
                    break
                elif stack:
                    item = pop_stack()

                else:
                    break
    for row_key in variables:
        for col_key in variables[row_key]:
            char_grid[row_key][col_key] = variables[row_key][col_key][0]
    print(calculate_cost(char_grid))
    save_mat(char_grid)

test_colouring()
main()


