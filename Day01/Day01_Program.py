from collections import Counter


with open('/Users/drew/Documents/AoC-2026/Day01/Day01_input.txt', 'r') as file:
    a = file.read().splitlines()

counts = Counter(a).most_common()

part1 = int(counts[0][0]) * int(counts[1][0]) * int(counts[2][0])
part2 = int(counts[-1][0]) * int(counts[-2][0]) * int(counts[-3][0])

print(part1)
print(part2)