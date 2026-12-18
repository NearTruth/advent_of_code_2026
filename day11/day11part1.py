acc = 2026
for line in open("11"):

    split_line = line.strip().split(" ")
    if len(split_line) > 5:
        if_op = split_line[7]
        arg1 = int(split_line[8])
        if if_op == ">":
            if acc <= arg1:
                continue
        else:
            if acc >= arg1:
                continue

    # no if statement
    op = split_line[3]
    arg1 = split_line[2]
    arg2 = split_line[4]
    if arg1 == "acc":
        arg1 = acc
        arg2 = int(arg2)
    else:
        arg1 = int(arg1)
        arg2 = acc

    if op == "+":
        acc = arg1 + arg2
    else:
        acc = arg1 - arg2

print(acc)
