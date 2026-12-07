from aoc import input, measure_us, str_replace, run_multi
import re

def part1():
  points: dict[set[int]] = {}
  
  for line in input():
    parts = line.split('-')
    points[int(parts[0])] = set(int(i) for i in parts[1].split(','))
  
  # get all connecting nodes
  keys = points.keys()
  pieces = {}
  for p in keys:
    for node in points[p]:
      if node not in pieces:
        pieces[node] = set()
 
      pieces[node].add(p)
      
      if p not in pieces:
        pieces[p] = set()
      pieces[p].add(node)
        
  print(points)
  print(pieces)

  # find corners
  corners: list[int] = []
  sides: list[int] = []
  middles: list[int] = []
  for p in pieces:
    neighbour_cnt = len(pieces[p])
    if neighbour_cnt == 2:
      corners.append(p)
      print(f'found corner: {p}')
    elif neighbour_cnt == 3:
      sides.append(p)
      print(f'found side: {p}')
    elif neighbour_cnt == 4:
      middles.append(p)
      print(f'found middle part: {p}')
    else:
      print('this shouldn\'t happen {p}')
      
  print(f'corners:{corners}')
  # try to complete a side to a corner
  side = [corners[0]]
  
  gogogo = True
  while gogogo:
    for s in sides:
      if side[-1] in pieces[s]:
        print(f'found connecting side: {s} for {side[-1]}')
        side.append(s)
        continue
      gogogo = False
      break
  for c in corners:
    if side[-1] in pieces[c] and c not in side:
      print(f'found end corner {pieces[side[-1]]}')
      side.append(c)
  print(f'sides: {side}')
  
# 4--9--2
# |  |  |
# 1--6--5
# |  |  |
# 3--8--7


def part2():
  pass
  
def main():
  with measure_us("part 1"):
    part1()
  with measure_us("part 2"):
    part2()


if __name__ == "__main__":
    main()
