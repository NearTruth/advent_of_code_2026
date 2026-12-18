def tuple_add_scal(a, b):
    return a[0] + b, a[1] + b

def process_first_section(split_line, accs):
    op = split_line[3]
    arg1 = split_line[2]
    arg2 = split_line[4]
    new_arr = []
    if op == "+":
        if arg1 == "acc":
            sub = int(arg2)
        else:
            sub = int(arg1)

        for i in range(len(accs)):
            new_arr.append(tuple_add_scal(accs[i], -sub))
    else:
        if arg1 == "acc":
            sub = int(arg2)
            for i in range(len(accs)):
                new_arr.append(tuple_add_scal(accs[i], sub))
        else:
            sub = int(arg1)

            for i in range(len(accs)-1, -1, -1):
                new_arr.append((sub - accs[i][1] + 1, sub - accs[i][0] + 1))
    return new_arr

def process_line(line, accs):
    split_line = line.strip().split(" ")
    out = []
    # we define the operation here
    if len(split_line) > 5:
        original = [x for x in accs]
        accs = process_first_section(split_line, accs)
        if_op = split_line[7]
        arg1 = int(split_line[8])
        if if_op == ">":
            for i in range(len(accs)):
                if accs[i][1] <= arg1+1:
                    accs[i] = (arg1, arg1)
                elif accs[i][0] < arg1 + 1:
                    accs[i] = (arg1+1, accs[i][1])
            for i in range(len(original)):
                if original[i][0] >= arg1+1:
                    original[i] = (arg1, arg1)
                elif original[i][1] > arg1+1:
                    original[i] = (original[i][0], arg1 + 1)
        else:
            for i in range(len(accs)):
                if accs[i][0] > arg1:
                    accs[i] = (arg1, arg1)
                elif accs[i][1] >= arg1:
                    accs[i] = (accs[i][0], arg1)
            for i in range(len(original)):
                if original[i][1] <= arg1:
                    original[i] = (arg1, arg1)
                elif original[i][0] < arg1:
                    original[i] = (arg1, original[i][1])
        accs = [x for x in accs if x[0] != x[1]]
        original = [x for x in original if x[0] != x[1]]
        i0 = 0
        i1 = 0
        if len(accs) == 0:
            curr_item = original[i1]
            i1 += 1
        elif len(original) == 0:
            curr_item = accs[i0]
            i0 += 1
        else:
            if accs[i0][0] > original[i1][0]:
                curr_item = original[i1]
                i1 += 1
            else:
                curr_item = accs[i0]
                i0 += 1
        while i0 < len(accs) or i1 < len(original):
            if i0 == len(accs):
                next_item = original[i1]
                i1 += 1
            elif i1 == len(original):
                next_item = accs[i0]
                i0 += 1
            else:
                if accs[i0][0] > original[i1][0]:
                    next_item = original[i1]
                    i1 += 1
                else:
                    next_item = accs[i0]
                    i0 += 1
            if curr_item[0] == curr_item[1]:
                continue
            if curr_item[1] < next_item[0]:
                out.append(curr_item)
                curr_item = next_item
            elif curr_item[1] >= next_item[0]:
                curr_item = (curr_item[0], next_item[1])
        out.append(curr_item)
        return out

    else:
        out = process_first_section(split_line, accs)

    return out

# we should use extents to store info
# (a, b) is the same as [a, b)
"""
extents = [(0, 10), (12, 13), (20, 24), (40, 100), (80, 110)]
line = open("testline").read().strip().split("\n")[0]
arr, original = process_line(line, extents)
print(arr)
print(original)

"""
lines = open("11").read().strip().split("\n")
accs = [(2026, 2027)]
for i in range(len(lines)-1, -1, -1):
    accs = process_line(lines[i], accs)
print(len(accs))
print(sum([x[1] - x[0] for x in accs]))