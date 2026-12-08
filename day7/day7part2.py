locations = {}  # store locations (x, y)
distances = {}  # store differences in location B - A and A - B
                # nested dictionary design {A : {B : (x, y)}, B: {A:(-x, -y)}}
relations = set()  # used to store relations (A, B, C) means B between A and C

def tuple_add(a, b):
    # a + b
    return a[0] + b[0], a[1] + b[1]

def tuple_sub(a, b):
    # a - b
    return a[0] - b[0], a[1] - b[1]

def tuple_scale(a, scaler):
    return a[0] * scaler, a[1] * scaler

def insert_distance(A:str, B:str, dist:tuple):
    if A in distances and B in distances[A]:
        if distances[A][B] != dist:
            print("Distance mismatch")

    if A not in distances:
        distances[A] = {}
    if B not in distances:
        distances[B] = {}
    distances[A][B] = dist
    distances[B][A] = (-dist[0], -dist[1])

def simplify_distances():
    to_delete = []
    for keyA in distances:
        for keyB in distances[keyA]:
            if keyB in locations and keyA not in locations:
                locations[keyA] = tuple_add(locations[keyB], distances[keyA][keyB])
                to_delete.append((keyA, keyB))
    """
    for keyA, keyB in to_delete:
        del distances[keyA][keyB]
        del distances[keyB][keyA]
    """

def simplify_relations_locations():
    # there are two ways relations are removed
    # 1. if two of the three points have been located, then the third can be found directly
    # 2. if the distance between two of the points have been found, then the two other distances can be found as well.

    # note that here, only two of the three distances need to be inserted for the rule to be removed - a path can be
    # found starting from any node in the triple to any other node in the triple
    # check for points
    to_delete = []
    for left, mid, right in relations:
        if left in locations and mid in locations and right not in locations:
            locations[right] = tuple_sub(tuple_scale(locations[mid], 2), locations[left])
        elif left not in locations and mid in locations and right in locations:
            locations[left] = tuple_sub(tuple_scale(locations[mid], 2), locations[right])
        elif left in locations and mid not in locations and right in locations:
            locations[mid] = tuple_scale(tuple_add(locations[left], locations[right]), 0.5)
        elif left in locations and mid in locations and right in locations:
            pass
        else:
            # more than two elements have unknown positions
            continue
        # to_delete.append((left, mid, right))
    for item in to_delete:
        relations.remove(item)

def simplify_relations_distances():
    to_delete = []
    for left, mid, right in relations:
        if mid in distances and left in distances[mid]:
            # we have a live connection between left and mid, we can add the connection to right
            if not (right in distances and mid in distances[right]):
                insert_distance(right, mid, distances[mid][left])
        elif mid in distances and right in distances[mid]:
            if not (left in distances and mid in distances[left]):
                insert_distance(left, mid, distances[mid][right])
        elif left in distances and right in distances[left]:
            if not (mid in distances and right in distances[mid]):
                insert_distance(mid, right, tuple_scale(distances[left][right], 0.5))
        else:
            continue
        # to_delete.append((left, mid, right))
    for item in to_delete:
        relations.remove(item)


def check_integrity_distances():
    integrity = True
    for keyA in distances:
        for keyB in distances[keyA]:
            if not (keyB in distances and keyA in distances[keyB]):
                integrity = False
    return integrity


def simplify():
    simplify_distances()
    simplify_relations_locations()
    simplify_relations_distances()


for line in open('test.txt'):
    split = line[:-1].split(" ")
    if split[2] == "between":
        relations.add((split[3], split[0], split[5]))
    elif split[2] == "at":
        locations[split[0]] = tuple(map(int, split[3].split(",")))
    else:
        # distances[A][B] = A - B
        dist = tuple(map(int, split[2].split(",")))
        insert_distance(split[0], split[4], dist)


while "X" not in locations:
    simplify()



print(locations["SHOVEL"])
print(locations)
print(distances)
print(relations)

