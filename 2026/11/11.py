from aoc import input, measure_us, str_replace, run_multi

def part1():
  acc: int = 412
  for line in input(1):
    tokens = line.split()
    if len(tokens) > 5:
      # there's an if
      # acc = acc + 48 if acc < 460
      if tokens[7] == '>' and acc <= int(tokens[8]):
        continue
      elif tokens[7] == '<' and acc >= int(tokens[8]):
        continue
    if tokens[2] == 'acc':
      term = int(tokens[4])
      if tokens[3] == '+':
        acc += term
      elif tokens[3] == '-':
        acc = acc- term
      else:
        print(f'ik snap er niets van: {parts}')

    else:
      term = int(tokens[2])
      if tokens[3] == '+':
        acc += term
      elif tokens[3] == '-':
        acc = term - acc
      else:
        print(f'ik snap er niets van: {parts}')
    
  print(f'acc: {acc}')

def part2():
  pass
  
def main():
  with measure_us("part 1"):
    part1()
  with measure_us("part 2"):
    part2()


if __name__ == "__main__":
    main()
