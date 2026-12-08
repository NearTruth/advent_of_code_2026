locations = {}
distances = {}
instructions = {}

def lookup(location):
    if location in locations:
        return locations[location]
    inst = instructions[location]
    print(inst)
    if len(inst) == 2:
        loc1 = lookup(inst[0])
        loc2 = lookup(inst[1])
        return (loc1[0] + loc2[0]) / 2, (loc1[1] + loc2[1]) / 2
    elif len(inst) == 3:
        loc1 = lookup(inst[0])
        loc2 = lookup(inst[1])
        return 2 * loc2[0] + loc1[0], 2 * loc2[1] + loc1[1]
    else:
        loc = lookup(inst[2])
        return loc[0] + inst[0], loc[1] + inst[1]

def simplify():
    for key in list(instructions):
        for inst in instructions[key]:
            if len(inst) == 2:
                if inst[0] in locations and inst[1] in locations and key not in locations:
                    loc1 = lookup(inst[0])
                    loc2 = lookup(inst[1])
                    locations[key] = (loc1[0] + loc2[0]) / 2, (loc1[1] + loc2[1]) / 2
                    continue
                # we have to add the
            elif len(inst) == 3:
                if inst[0] in locations and inst[1] in locations and key not in locations:
                    loc1 = lookup(inst[0])
                    loc2 = lookup(inst[1])
                    locations[key] = 2 * loc2[0] + loc1[0], 2 * loc2[1] + loc1[1]
            else:
                if inst[2] in locations and key not in locations:
                    loc = lookup(inst[2])
                    locations[key] = loc[0] + inst[0], loc[1] + inst[1]
    for key in list(instructions):
        if key in locations:
            del instructions[key]




for line in open('7'):
    split = line[:-1].split(" ")
    if split[2] == "between":
        if split[0] not in instructions:
            instructions[split[0]] = []
        instructions[split[0]].append((split[3], split[5]))
        if split[3] not in instructions:
            instructions[split[3]] = []
        instructions[split[3]].append((split[5], split[0], 1))
        if split[5] not in instructions:
            instructions[split[5]] = []
        instructions[split[5]].append((split[3], split[0], 1))
    elif split[2] == "at":
        locations[split[0]] = tuple(map(int, split[3].split(",")))
    else:
        if split[0] not in instructions:
            instructions[split[0]] = []
        lst = [x for x in map(int, split[2].split(","))]
        lst.append(split[4])
        lst.append(0)
        instructions[split[0]].append(lst)
        if split[4] not in instructions:
            instructions[split[4]] = []
        lst = [-x for x in map(int, split[2].split(","))]
        lst.append(split[0])
        lst.append(0)
        instructions[split[4]].append(lst)

print(instructions)
l = len(instructions)
while "X" not in locations:
    simplify()
    print(len(instructions))
    if l == len(instructions):
        break
    l = len(instructions)
print(instructions)
print(locations)


for key in list(instructions):
    for inst in instructions[key]:
        if len(inst) == 2:
            if inst[0] in locations:
                print(f"{inst[0]} {inst}")
                print(f"    {instructions[key]}")
            elif inst[1] in locations:
                print(f"{inst[1]} {inst}")
                print(f"    {instructions[key]}")
        elif len(inst) == 3:
            if inst[0] in locations:
                print(f"{inst[0]} {inst}")
                print(f"    {instructions[key]}")
            elif inst[1] in locations:
                print(f"{inst[1]} {inst}")
                print(f"    {instructions[key]}")
        else:
            if inst[2] in locations:
                print(f"{inst[2]} {inst}")