# this is a simple convolution operator
with open('3') as f:
    lines = f.read().strip().split('\n')
    width = len(lines[0])
    height = len(lines)
    max_size = min(width, height)
    count = 0
    for w in range(1, max_size + 1):
        for i in range(height - w):
            for j in range(width - w):
                for square in range(w):
                    if lines[i][j + square] == "#" \
                        and lines[i + w - square][j] == "#" \
                        and lines[i + square][j+w]=="#" \
                        and lines[i+w][j+w - square]=="#":
                        count += 1
                        #print(f"{w} {i} {j} {square}")
    print(count)
    print(width)
    print(height)