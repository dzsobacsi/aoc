
x = 50
count = 0

def move(x, direction, distance):
    if direction == 'R':
        x += distance

    if direction == 'L':
        x -= distance

    return x % 100


with open('01_inp.txt', 'r') as file:
    lines = file.readlines()



for line in lines:
    direction = line[0]
    distance = int(line[1:])

    x = move(x, direction, distance)
    if x == 0:
        count += 1

print(count)


