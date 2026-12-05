

def main():
    size = 1000
    counts = []
    for _ in range(size):
        counts.append(0)
    with open("1") as f:
        for line in f.readlines():
            counts[int(line)] += 1

    max = 0
    max_index = 0
    second_max = 0
    second_max_index = 0
    third_max = 0
    third_max_index = 0
    for i in range(len(counts)):
        count = 100 - counts[i]
        if count == 100:
            continue
        if count > max:
            third_max = second_max
            second_max = max
            max = count
            third_max_index = second_max_index
            second_max_index = max_index
            max_index = i

        elif count > second_max:
            third_max = second_max
            second_max = count
            third_max_index = second_max_index
            second_max_index = i
        elif count > third_max:
            third_max = count
            third_max_index = i


    print(f"{max} {second_max} {third_max}")
    print(f"{max_index} {second_max_index} {third_max_index}")
    print(max_index * second_max_index * third_max_index)

if __name__ == '__main__':
    l = [x for x in map(lambda x: int(x), open('1'))]
    l = sorted([(l.count(y), y) for y in set(l)])
    print(l[0][1] * l[1][1] * l[2][1])
    main()