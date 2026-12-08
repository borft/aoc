from aoc import input, measure_us, str_replace, run_multi


def make_seed(seed: str, length: int) -> str:
  c = 1
  discard = 0
  while True:
    if len(seed) > length:
      return seed

    new_part = seed[(c-1):(c+c-1)][::-1]
    print(f' adding {new_part} to {seed}')
    seed += new_part

    # print(f'{c} :: {length} :: {seed}')
    c += 1

def make_seed2(seed: str, length: int) -> (str, int):
  c = 1
  discard = 0
  while True:
    if len(seed) + discard > length:
      return seed, discard

    new_part = seed[(c-1-discard):(c+c-1-discard)][::-1]
    #print(f' adding {new_part} to {seed}')
    seed += new_part

    # print(f'{c} :: {length} :: {seed}')

    #print(f'{c} // {len(seed)} // discard: {discard} // {seed}')
    seed = seed[1:]
    discard = c


    c += 1

    # if c > 5:
    #   return seed


def get_config(test=False) -> dict:
  c = {}
  for line in input(test):
    parts = line.lower().split(': ')
    if parts[0][0] == 'p':
      c[parts[0]] = int(parts[1])
    else:
      c[parts[0]] = parts[1]

  return c


def part1():
  # parse config
  c = get_config()

  seed_length = c['password length'] + c['password start']
  seed = make_seed(c['seed'], seed_length)

  password = seed[int(c['password start'])-1:seed_length-1]
  print(f'got password: {password}')


def part2():
  # parse config
  c = get_config()

  c['password start'] += 100000000000000

  seed_length = (c['password length']) + c['password start']
  seed, discard = make_seed2(c['seed'], seed_length)


  # print(c)
  # print(seed)
  password = seed[int(c['password start'])-1-discard:seed_length-1-discard]
  print(f'got password: {password}')

def main():
  with measure_us("part 1"):
    part1()
  with measure_us("part 2"):
    part2()


if __name__ == "__main__":
    main()
