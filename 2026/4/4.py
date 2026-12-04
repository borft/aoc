from aoc import input, measure_us, str_replace, run_multi
from math import ceil

_LINE: str = ""
def _init_worker(line: str) -> None:
    global _LINE
    _LINE = line

def part1():
    with measure_us("part 1"):
        instr_cnt = 0

        for line in list(input()):
            prev_instr_cnt = instr_cnt
            instruction = ''
            if len(line) * '?' == line:
                instruction = 'c'
                instr_cnt += 1
            elif '?' not in line:
                # length of instruction
                max_l = len(line)
                # number of unique chars
                min_l = len(set(line))
                if min_l == 1:
                    # eg. v
                    instruction = ''.join(set(line))
                    instr_cnt += 1
                elif min_l == max_l:
                    # eg. vr
                    instruction = line
                    instr_cnt += min_l
                else:
                    # eg. vrvr -> 2,4
                    # print(f'testing {line} -> {min_l}:{max_l} {instr_cnt}')
                    for i in range(min_l, max_l+1):
                        # we try chunks of size min_l to max_l
                        chunk = line[0:i]
                        # print(f'testing if {line} in {chunk * ceil(len(line)/i)} -- {i}')
                        if line in chunk * ceil(len(line)/i):
                            instruction = line
                            # print(f'adding {i} to {instr_cnt} for {line}')
                            instr_cnt += i
                            break

            else:

                # length of instruction
                max_l = len(line)
                # number of unique chars, excluding ?
                min_l = len(set(line)) -1

                if min_l == 1:
                    # there's only one char
                    # ??b?????
                    instruction = set(line).remove('?')
                    instr_cnt += 1
                else:
                    # ?rv --> vr(2) --> 2,3
                    # ??bg?v?? --> v?br(4) --> 3,8
                    # o??v???y --> o?yv?(5) --> 3,8
                    stop = False
                    for i in range(min_l, max_l+1):
                        if stop:
                            break
                        for j in range(0, len(line)-i+1):
                            chunk = list(line[j:i+j])
                            #print(f'{line} -> {chunk} for {i}:{j}')

                            # now see if the chuck can fit
                            # barcode = chunk * ceil(len(line)/i)
                            for k in range(0, len(line)):
                                pos = k % i

                                if line[k] == chunk[pos]:
                                    # if chars match, no problem
                                    continue
                                else:
                                    # no match, can be OK
                                    if line[k] == '?':
                                        continue
                                    elif chunk[pos] == '?':
                                        # replace the wildcard with the letter, and continue
                                        chunk[pos] = line[k]
                                    else:
                                        # no good
                                        break
                            else:
                                # it's a match
                                instruction =  chunk * ceil(len(line)/i)
                                instr_cnt += i
                                stop = True
                                break



            # if  1 or instr_cnt - prev_instr_cnt > 6:
            #     print(f'{line} c: {instr_cnt} // {instr_cnt - prev_instr_cnt} --> {instruction}')
            if instr_cnt == prev_instr_cnt or instr_cnt - prev_instr_cnt > len(line):
                ## no good
                print(f'FAIL: {line}')
                exit(1)
        print(f'part 1: {instr_cnt}')

    # 7492 too low
    # 7895 too low
    # 8177 too high
    # 8157 was the right one

def check_chunk(line: list[str], length: int) -> tuple[bool, int]:

    cache = set()
    for j in range(0, len(line)-length+1):
        chunk = ''.join(line[j:length+j])
        if chunk in cache:
            continue
        # avoid testing the same chunk more than once
        cache.add(chunk)
        chunk = list(chunk)

        # now see if the chuck can fit
        for k, target in enumerate(line):
            pos = k % length
            if target == '?':
                continue
            elif target == chunk[pos]:
                # if chars match, no problem
                continue
            else:
                if chunk[pos] == '?':
                    # replace the wildcard with the letter, and continue
                    # now update all wildcards
                    chunk[pos] = target
                else:
                    # no good
                    break
        else:
            # it's a match
            print(f'Found a match for {length}')
            return (True, length)
    return (False, length)


def check_chunk_tuple(args: int) -> bool:
    return check_chunk(line=_LINE, length=args)

def part2():
    with measure_us("part 2"):
        line = list(''.join(input()))

        # length of instruction
        max_l = len(line)
        # number of unique chars, excluding ?
        min_l = len(set(line)) -1

        task_args = range(min_l, max_l+1)

        results = {}
        for result in run_multi(check_chunk_tuple, task_args, initializer=_init_worker, initargs=(line,)):
            results[result[1]] = result[0]

            if result[0]:
                for r in results:
                    if results[r]:
                        print(f'best found solution: {r}')
                        stop = True
                        break
                if stop:
                    break


def main():
    part1()
    part2()


if __name__ == "__main__":
    main()
