with open('input.txt', 'r') as file:
    line = file.readline()


intervals = line.split(',')

def is_invalid(s: str) -> int:
    length = len(s)
    for repeats in range(2, length + 1):
        if length % repeats:
            continue
        sublength = length // repeats

        if s == s[:sublength] * repeats:
            #print(x)
            return int(s)
    return 0

count = 0
for interval in intervals:
    start, end = interval.split('-')
    start = int(start)
    end = int(end)

    for i in range(start, end + 1):
        count += is_invalid(str(i))

print(count)

