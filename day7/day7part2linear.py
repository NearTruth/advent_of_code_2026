# we write gaussian elim forward sub with pivot
# matrix should be row major order

def elim(matrix, result):
    assert len(result) == len(matrix)
    width = len(matrix[0])
    row = 0
    for col in range(width):
        if row == len(matrix):
            break
        skip = False
        if matrix[row][col] == 0:
            skip = True
            # pivot
            for candidate in range(row+1, len(matrix)):
                if matrix[candidate][col] != 0:
                    temp = matrix[candidate]
                    matrix[candidate] = matrix[row]
                    matrix[row] = temp
                    temp = result[candidate]
                    result[candidate] = result[row]
                    result[row] = temp
                    skip = False
                    break
        if not skip:
            for i in range(row+1, len(matrix)):
                mult = matrix[i][col] / matrix[row][col]
                for j in range(col, len(matrix[0])):
                    matrix[i][j] -= mult * matrix[row][j]
                result[i] -= mult * result[row]
        else:
            row -= 1
        row += 1

def print_mat(mat):
    for row in mat:
        print(row)

vars = set()
equations = []
results = []

for line in open('7'):
    split = line[:-1].split(" ")
    if split[2] == "between":
        equations.append((split[3], split[0], split[5]))
        vars.add(split[0])
        vars.add(split[3])
        vars.add(split[5])
        results.append((0, 0))
    elif split[2] == "at":
        equations.append((split[0]))
        vars.add(split[0])
        results.append(tuple(map(int, split[3].split(","))))
        # locations[split[0]] =
    else:
        # distances[A][B] = A - B
        dist = tuple(map(int, split[2].split(",")))
        results.append(dist)
        vars.add(split[0])
        vars.add(split[4])
        equations.append((split[0], split[4]))

num_vars = len(vars)
vars_lst = [x for x in vars if x != "X"]
lookup = {vars_lst[i]: i for i in range(len(vars_lst))}
lookup["X"] = num_vars - 1
kys1 = []
kys2 = []
res1 = [x[0] for x in results]
res2 = [x[1]  for x in results]
for equation in equations:
    row1 = [0 for _ in range(num_vars)]
    row2 = [0 for _ in range(num_vars)]
    if type(equation) == str:
        row1[lookup[equation]] = 1
        row2[lookup[equation]] = 1
    elif len(equation) == 2:
        row1[lookup[equation[0]]] = 1
        row2[lookup[equation[0]]] = 1
        row1[lookup[equation[1]]] = -1
        row2[lookup[equation[1]]] = -1
    elif len(equation) == 3:
        row1[lookup[equation[0]]] = -1
        row2[lookup[equation[0]]] = -1
        row1[lookup[equation[1]]] = 2
        row2[lookup[equation[1]]] = 2
        row1[lookup[equation[2]]] = -1
        row2[lookup[equation[2]]] = -1
    kys1.append(row1)
    kys2.append(row2)
print()
elim(kys1, res2)
print_mat(kys1)
max_index = max([i for i in range(len(kys1)) if kys1[i][-1] != 0])
print(kys1[max_index][-1])
print(res2[max_index])


