with open('input.txt', 'r') as file:
    line = file.readline()


intervals = line.split(',')

def is_invalid(x: str) -> bool:
    l = len(x)
    if x[:l//2] == x[l//2:]:
        return int(x)
    return 0

count = 0
for interval in intervals:
    start, end = interval.split('-')
    start = int(start)
    end = int(end)

    for i in range(start, end + 1):
        count += is_invalid(str(i))

print(count)

