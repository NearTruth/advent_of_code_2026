adj_lst = {}
for line in open("6"):
    split  = line[:-1].split("-")
    n = int(split[0])
    if n not in adj_lst:
        adj_lst[n] = []
    for num_str in split[1].split(","):
        num = int(num_str)
        if num not in adj_lst:
            adj_lst[num] = []
        adj_lst[n].append(num)
        adj_lst[num].append(n)
print(adj_lst)

corner = [key for key in adj_lst if len(adj_lst[key]) == 2]





"""
while corner[0] != corner[1]:
    c1 = adj_lst[corner[0]][0]
    c2 = adj_lst[corner[0]][1]
    corner[0] = list((set(adj_lst[c1]) & set(adj_lst[c2])) - {corner[0]})[0]
    adj_lst[corner[0]].remove(c1)
    adj_lst[corner[0]].remove(c2)
    c1 = adj_lst[corner[1]][0]
    c2 = adj_lst[corner[1]][1]
    corner[1] = list((set(adj_lst[c1]) & set(adj_lst[c2])) - {corner[1]})[0]
    if corner[0] == corner[1]:
        break
    adj_lst[corner[1]].remove(c1)
    adj_lst[corner[1]].remove(c2)
print(corner)

"""

alive_links = {key: [x for x in adj_lst[key]] for key in adj_lst}

def visit(node):
    for adj in adj_lst[node]:
        if node in alive_links[adj]:
            alive_links[adj].remove(node)

y_dir, x_dir, start = None, None, None
coords = {}
origin = corner[0]
coords[origin] = (0, 0)
corner = set(corner[1:])
start = origin
x_dir = adj_lst[origin][0]
y_dir = adj_lst[origin][1]
while start not in corner:
    next_start = x_dir
    coords[x_dir] = (coords[start][0] + 1, 0)
    alive_links[x_dir].remove(start)
    diag = list((set(alive_links[x_dir]) & set(alive_links[y_dir])))[0]
    next_y_dir = diag
    if x_dir not in corner:
        alive_links[x_dir].remove(diag)
        next_x_dir = alive_links[x_dir][0]
        alive_links[x_dir].append(diag)
    else:
        next_x_dir = x_dir

    while start not in corner:
        visit(start)
        coords[y_dir] = (coords[start][0], coords[start][1] + 1)
        diag = list((set(alive_links[x_dir]) & set(alive_links[y_dir])))[0]
        alive_links[y_dir].remove(diag)
        start = y_dir
        if y_dir not in corner:
            y_dir = alive_links[y_dir][0]
        x_dir = diag
    corner.remove(y_dir)
    corner.add(x_dir)
    start = next_start
    y_dir = next_y_dir
    x_dir = next_x_dir

start = x_dir
corner.remove(start)
while start not in corner:
    visit(start)
    y_dir = alive_links[start][0]
    coords[y_dir] = (coords[start][0], coords[start][1] + 1)
    start = y_dir
dir1= coords[adj_lst[start][0]]
dir2 = coords[adj_lst[start][1]]
coords[start] = (max(dir1[0], dir2[0]), max(dir1[1], dir2[1]))

print(coords[1])
print(coords[2])
print(coords[3])
print(coords[2026])




