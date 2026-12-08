from aoc import input, measure_us, str_replace, run_multi

def get_input(test=False) -> dict:

    instr = {}
    dups = []

    dupes = {}

    for line in input(test):
        words = line.split()
        loc = words[0]


        if loc not in instr:
            instr[loc] = {}

        dupe_key = ' '.join(words[1:])
        if dupe_key not in dupes:
            dupes[dupe_key] = []
        dupes[dupe_key].append(loc)
        if 'dupe_keys' not in instr[loc]:
            instr[loc]['dupe_keys'] = []

        instr[loc]['dupe_keys'].append(dupe_key)
        if words[2] == 'at':
            # exact loc known
            # A is at 10606,13707
            instr[loc]['at'] = [int(i) for i in words[3].split(',')]
        elif words[2] == 'between':
            # middle between 2 points
            # D is between E and B
            instr[loc]['between'] = [words[3], words[5]]
        elif words[1] == 'is':
            # relative loc
            # B is +17,-161 from A
            instr[loc]['rel'] = {
                'coords': [int(i) for i in words[2].split(',')],
                'from': words[4]
                }

            if words[4] not in instr:
                instr[words[4]] = {'dupe_keys': []}
            if 'rel' not in instr[words[4]]:
                instr[words[4]]['rel'] = {
                    'coords': [-int(i) for i in words[2].split(',')],
                    'from': loc
                    }
                t_dupe_key = f"is {instr[words[4]]['rel']['coords'][0]},{instr[words[4]]['rel']['coords'][1]} from {loc}"
                instr[words[4]]['dupe_keys'].append(t_dupe_key)
                if t_dupe_key not in dupes:
                    dupes[t_dupe_key] = []
                dupes[t_dupe_key].append(words[4])



    ## Need reverse rules
    ## eg X is 10,10 FROM Y implies Y is -10,10 from X


    return instr, dupes





def part1():
    instructions, duplicates = get_input()


    counter = 0

    while True:
        print(f'running for loop {counter}')
        counter += 1
        changes = 0
        for i in instructions:
            instruction = instructions[i]
            if 'at' in instruction:
                continue
            if 'between' in instruction:
                # between to points, check if we can resolve
                f = instruction['between'][0]
                s = instruction['between'][1]
                if f in instructions and s in instructions:
                    if 'at' in instructions[f] and 'at' in instructions[s]:
                        # we know both
                        x = int((instructions[f]['at'][0] + instructions[s]['at'][0]) / 2)
                        y = int((instructions[f]['at'][1] + instructions[s]['at'][1]) / 2)
                        instructions[i]['at'] = [x,y]
                        changes += 1
                        continue

            if 'rel' in instruction:
                if instruction['rel']['from'] in instructions:
                    rel_from = instructions[instruction['rel']['from']]
                    if 'at' in rel_from:
                        x = rel_from['at'][0] + instruction['rel']['coords'][0]
                        y = rel_from['at'][1] + instruction['rel']['coords'][1]
                        instructions[i]['at'] = [x,y]
                        changes += 1


        for i in instructions:
            instruction = instructions[i]
            if 'at' in instruction:
                for dupe_key in instruction['dupe_keys']:
                    if len(duplicates[dupe_key]) > 1:
                        # update dupes
                        for l in duplicates[dupe_key]:
                            if 'at' not in instructions[l]:
                                print(f'resolving duplicates: {i} -> {l} for {dupe_key}')
                                instructions[l]['at'] = instruction['at']
                                changes += 1

        if changes == 0:
            break


        if 'at' in instructions['SHOVEL'] and 'at' in instructions['X']:
            break

    #print(duplicates)
    for i in instructions:
        if len(instructions[i]['dupe_keys']) > 0:
            print(f'{i} --> {instructions[i]}')
    print(f"shovel: {instructions['SHOVEL']}")
    #print(f"shovel at: {instructions['SHOVEL']['at']}")
    print(f"x at: {instructions['X']}")



def part2():
    pass

def main():
    with measure_us("part 1"):
        part1()
    with measure_us("part 2"):
        part2()


if __name__ == "__main__":
    main()
