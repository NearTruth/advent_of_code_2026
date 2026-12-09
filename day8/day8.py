import math
split_str = [x.split(":")[1][1:] for x in open("8").read().splitlines()]
seed = split_str[0]
seed_len = len(seed)
pass_start = int(split_str[1])  + 100000000000000
pass_len = int(split_str[2])


def make_string(seed, n):
    string = seed
    for iter in range(1, n+1):
        added = string[iter-1:2*iter-1][::-1]
        string += added
    return string

def find_location(start, target_len):
    # assume for now that the target lies completely inside one extent
    ### # ## ### ####
    left_n = triangle_less(start - seed_len)
    left = seed_len + (left_n * (left_n - 1)) / 2
    right_n = triangle_less(start + target_len - seed_len)
    right = seed_len + (right_n * (right_n - 1)) / 2
    if left != right:
        print("target is cut in half")
        return start, target_len
    extent_start = start - left  # this represents the index of start within the nth extent
    # the extent is length n
    # so we should search for the reverse string
    rev_start = left_n - extent_start - target_len
    return left_n - 1 + rev_start, target_len



def triangle_less(n):
    return math.floor((math.sqrt(8 * n + 1)+1) / 2)

ss = make_string(seed, 180)
start, leng = find_location(pass_start-1, pass_len)
start = int(start)
print(ss[start:start+leng][::-1])
start, leng = find_location(start, leng)
start = int(start)
print(start, leng)

print(ss[start:start+leng])

