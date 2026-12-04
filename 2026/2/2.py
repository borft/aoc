from aoc import input, sorted_dict

def get_distance(start_char: char, end_char: char):
    #hack: double the list for roll over
    # so we don't need a complicated cyclic method
    waypoints = list('roygbvroygbv')
    t = 0

    print(f'getting distance from {start_char} to {end_char}')
    for w in waypoints:
        if w == start_char and t == 0:
            t += 1
        elif t > 0 and w == end_char:
            print(f'got {t}')
            return t
        elif t > 0:
            t += 1


distance = 0
program = input()[0]
start_char = 'r'
for inst in list(program):
    distance += get_distance(start_char, inst)
    start_char = inst

print(f'1: total distance: {distance}')

## rearrange
program = list(input()[0])

new_program = []
for w in list('rvbgyo'):
    print(f'looking for {w}')
    c = program.count(w)
    new_program.append(w*c)

new_program = ''.join(new_program)

distance = 0
start_char = 'r'
for inst in list(new_program):
    distance += get_distance(start_char, inst)
    start_char = inst

print(f'2: new program: {new_program}')
print(f'2: total distance: {distance}')
