
vals = {"0"}
prev_vals = {"0"}
while True:
    card = len(vals)
    new_vals = set()
    for val in prev_vals:
    # append 5
        new_vals.add(str(int(val + "5")) if int(val + "5")<10000 else "0")
    # append 3
        new_vals.add(str(int(val + "3")) if int(val + "3")<10000 else "0")
    # times 6
        new_vals.add(str(int(val) * 6)if int(val) * 6<10000 else "0")
    # times 7
        new_vals.add(str(int(val) * 7)if int(val) * 7<10000 else "0")
    # div 3
        new_vals.add(str(int(val) // 3))
    # repl 0 with 9
        new_vals.add(val.replace("0", "9"))
    # repl 1 with 9
        new_vals.add(val.replace("1", "9"))
    # oct
        new_vals.add(oct(int(val))[2:] if len(oct(int(val))[2:]) < 5 else "0")
    # bksp
        new_vals.add(val[:-1] if len(val) > 1 else "0")
    vals.update(new_vals)
    if card == len(vals):
        break
    prev_vals = new_vals
print(sum([int(v) for v in vals]))



