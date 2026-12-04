from collections import Counter
wps = ['r', 'o', 'y', 'g', 'b', 'v']
pos = 'r'
distance = 0

with open('/Users/drew/Documents/AoC-2026/Day02/Day02_input.txt', 'r') as prog:
    prglines = prog.read()
    for instr in prglines:
        if pos == instr:
            distance += 6
        else:
            indpos = wps.index(pos)
            indinstr = wps.index(instr)
            if indpos < indinstr:
                distance += (indinstr - indpos)
            else:
                distance += (6 - indpos + indinstr)
        pos = instr

print("Distance traveled is", distance)

pos = 'r'
distance = 0

newprg = list(prglines)
counts = Counter(newprg)
distance += ((counts[pos] - 1) * 6) + 5
print(distance)
for count in range(5, 1, -1):
    pos = wps[count]
    distance += ((counts[pos] - 1) * 6) + 5

pos = 'o'
distance += ((counts[pos]) * 6)

print(distance)
