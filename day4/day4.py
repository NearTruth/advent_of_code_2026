import math
def main():
    with open("4") as f:
        sum = 0
        str = ""
        for line in f:
            line = line.strip()
            str += line
        print(solve(str))

def solve(line):
    l = len(line)
    for w in range(1, l+1):
        best = ["?"] * w
        solved = True
        for j in range(l // w + (l % w != 0)):
            substr = line[j * w: (j + 1) * w]
            for i in range(len(substr)):
                if best[i] != "?" and substr[i] != "?" and substr[i] != best[i]:
                    solved = False
                    break
                elif best[i] == "?" and substr[i] != best[i]:
                    best[i] = substr[i]
            if not solved:
                break
        if solved:
            return len(best)
    return l


if __name__ == "__main__":
    # print(solve("??v"))
    main()
