dist_tbl = {
    "r" : 0,
    "o" : 1,
    "y" : 2,
    "g" : 3,
    "b" : 4,
    "v" : 5,
}

count_tbl = {
    "r" : 0,
    "o" : 0,
    "y" : 0,
    "g" : 0,
    "b" : 0,
    "v" : 0,
}
"""
some formulas:
dist between colour and itself: 6
dist between any two colours A and B: 
    if B comes after A and start A: dist = B - A
    if A comes after B and start A: dist = (6 - A) + B
    

                
                
roygbvroygbvroygbv
6 + 5 + 6 + 6 + 5 + 5
"""
def main():
    with open('2') as f:
        line = f.readline().strip()
        current_colour = "r"
        total = 0
        for colour in line:
            if colour == current_colour:
                total += 6
            elif dist_tbl[colour] > dist_tbl[current_colour]:
                total += dist_tbl[colour] - dist_tbl[current_colour]
                current_colour = colour
            else:
                total += (6 - dist_tbl[current_colour]) + dist_tbl[colour]
                current_colour = colour
        print(total)

if __name__ == '__main__':
    main()
    with open('test.txt') as f:
        line = f.readline().strip()
        #line = "roygbvroygbvroygbv"
        for colour in line:
            count_tbl[colour] += 1
    dist = 0
    curr_colour = "r"
    for colour in "rvbgyo":
        if count_tbl[colour] > 0:
            if colour == curr_colour:
                dist += 6
            elif dist_tbl[colour] > dist_tbl[curr_colour]:
                dist += dist_tbl[colour] - dist_tbl[curr_colour]
                curr_colour = colour
            else:
                dist += (6 - dist_tbl[curr_colour]) + dist_tbl[colour]
                curr_colour = colour
            count_tbl[curr_colour] -= 1
            dist += 6 * count_tbl[curr_colour]
    print(dist)