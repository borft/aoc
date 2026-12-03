from aoc import input


tiles = []
for line in input(1):
    tiles.append([int(i) for i in line.split(',')])
    
max_area = 0
tc = len(tiles)

for i in range(0, tc):
  for j in range(i+1, tc):
    
    # calculate area
    w = abs(tiles[i][0] - tiles[j][0]) + 1
    h = abs(tiles[i][1] - tiles[j][1]) + 1
    area = w*h
    
    if area > max_area:
      max_area = area
      
      
      
print(f'found part1: {max_area}')



def in_red_green_area(x: int, y: int, tiles: list) -> bool:
  c1 = tiles[x]
  c2 = tiles[y]
  
  # we check if there are points inside the square, of not,
  # it's either fully contained, or fully outside
  min_x = min(c1[0], c2[0])
  max_x = max(c1[0], c2[0])

  min_y = min(c1[1], c2[1])
  max_y = max(c1[1], c2[1])
  
  for t in tiles:
    if t == c1 or t == c2:
      continue
    
    if t[0] == c1[0] and not min(c1[1], t[1]) <= c2[1] <= max(c1[1], t[1]):
      print(f'rejecting {c1}x{c2} because {t}')
      return False
    
    if t[1] == c1[1] and not min(c1[0], t[0]) <= c2[0] <= max(c1[0], t[0]):
      print(f'rejecting {c1}x{c2} because {t}')
      return False

    
    if min_x <= t[0] <= max_x and min_y <= t[1] <= max_y:

      if min_x < t[0] < max_x or min_y < t[1] < max_y:
        # this tile is contained in the square
        return False
  
  # now we need to check if the whole area is not outside

    
  return True
  


max_area = 0
for i in range(0, tc):
  for j in range(i+1, tc):
    
    # calculate area
    w = abs(tiles[i][0] - tiles[j][0]) + 1
    h = abs(tiles[i][1] - tiles[j][1]) + 1
    area = w*h
    
    if area > max_area and in_red_green_area(i, j, tiles):
     print(f'setting max to {area} with {tiles[i]}x{tiles[j]}')
     max_area = area
      
## wrong: 4518426800
print(f'found part2: {max_area}')
