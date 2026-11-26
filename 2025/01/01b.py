
x = 50
count = 0

def move(x, direction, distance):
    start = x
    c = 0
    if direction == 'R':
        x += distance

    if direction == 'L':
        x -= distance

   

    newpos = x % 100
    c = abs(x // 100)

    if x % 100 == 0 and direction == 'L':
        c += 1

    if start == 0 and direction == 'L':
        c -= 1


    return newpos, c


with open('01_inp.txt', 'r') as file:
    lines = file.readlines()



for line in lines:
    direction = line[0]
    distance = int(line[1:])

    x, c = move(x, direction, distance)

    print(direction, distance, x, c)

    count += c

print(count)
