l=[x for x in map(lambda x:int(x),open('1'))]
l,i=zip(*sorted([(l.count(y),y) for y in set(l)]))
print(i[0]*i[1]*i[2])