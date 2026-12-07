from aoc import input, measure_us, str_replace, run_multi
import re
from math import floor
import sys

def make_int(input: any) -> int:
  if input == '':
    return 0
  return int(input)

def parse_buttons(input: str) -> dict:
  # [9] [*9] [/2] [1->9] [oct] [bksp]
  print(input)
  buttons = [b.replace('[','').replace(']','') for b in input.split()]

  ops = {}
  for b in buttons:
    if re.match(r'^\d$', b):
      # this is a number
      f = lambda s,b=b : f'{s}{b}'
    elif b[0] == '*':
      f = lambda s,b=b : make_int(s) * make_int(b[1])
    elif b[0] == '/':
      f = lambda s,b=b : floor(make_int(s) / make_int(b[1]))
    elif b[1] == '-':
      print(f'replacing {b[0]} with {b[3]}')
      f = lambda s,b=b : str(make_int(s)).replace(b[0], b[3])
    elif b == 'oct':
      f = lambda s : str(oct(make_int(s)))[2:]
    elif b == 'bksp':
      f = lambda s : str(s)[:-1]
    else:
      print(f'uhnkown button: {b}')
    ops[b] = f
  return ops

def part1():
  ops = parse_buttons(input()[0])
  keys = ops.keys()
  
  results = set()

  print(f'keys: {keys}')
  for i in keys:
    first = ops[i]('')
    results.add(make_int(first))
    for j in keys:
      second = ops[j](first)
      results.add(make_int(second))
      for k in keys:
        r = make_int(ops[k](second))
        # print(f' {i}:{j}:{k} -> {r}')
        results.add(r)

  print(sorted(results))
  print(sum(results))  
  # 21921 too low
  
  


def push_button(r, ops, values):
  for o in ops:
    # print(f'calling: {o}')
    v = make_int(ops[o](r))
    if v < 10000 and v not in values:
        values.add(v)
        push_button(v, ops, values)
    #print(values)


def part2():
  ops = parse_buttons(input()[0])
  keys = ops.keys()
  
  values = set()
  sys.setrecursionlimit(5000)
  push_button('', ops, values)

  #print(sorted(values))
  print(sum(values))  
  
  # too low 71110
  
def main():
  with measure_us("part 1"):
    part1()
  with measure_us("part 2"):
    part2()


if __name__ == "__main__":
    main()
