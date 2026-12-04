from aoc import input, measure_us
from math import floor

def get_squares(height: int, width: int, forest: list[list]) -> int:
    square_count = 0
    # look for trees on the same height, and check if they form a square
    for w in range(width+1, forest_width):
        char = forest[height][w]
        if char == '#':
            # found another tree, let's checkif we can find 2 more
            distance = w - width
            if height + distance < forest_height and forest[height + distance][width] == '#' and forest[height + distance][width + distance] == '#':
                ## found one
                square_count +=1
                # print(f'found square h{height}:w{width} / {distance}')
    return square_count


def get_squares2(height: int, width: int, forest: list[list], square_cache: list) -> int:
    square_count = 0


    # determine max distance
    max_distance = floor((forest_height + forest_width)/2)

    for h in range(height, forest_height):
        for w in range(width, forest_width):

            if w == width and h == height:
                # that's the current char, ignore that
                continue
            #print(f'considering {h},{w} from {height},{width} // {forest_height},{forest_width}')
            distance = w - width + h - height
            if distance > max_distance:
                break

            # now check if we have found a tree
            if forest[h][w] == '#':
                # print(f'found second tree {h},{w} / {distance}')
                # can we make a square?
                # we need 2 more points relative 2 the 2 we found
                dheight = h - height
                dwidth = w - width

                nheight1 = h + dwidth
                nwidth1 = w - dheight



                if 0 <= nheight1 < forest_height and 0 <= nwidth1 <=forest_width and forest[nheight1][nwidth1] == '#':
                    # print(f'found 3rd tree {nheight1},{nwidth1} / {distance}')
                    pass
                else:
                    continue

                nheight2 = nheight1 - dheight
                nwidth2 = nwidth1 - dwidth
                # print(f'looking for  4th tree {nheight2},{nwidth2} / {distance}')
                if 0 <= nheight2 < forest_height and 0 <= nwidth2 <= forest_width and forest[nheight2][nwidth2] == '#':
                   # print(f'found 4th tree {nheight2},{nwidth2} / {distance}')

                    coords = sorted([(height, width), (h, w), (nheight1, nwidth1), (nheight2, nwidth2)])

                    if coords not in square_cache:
                        #print(f'{coords} not in {square_cache}')
                        square_count += 1
                        square_cache.append(coords)



    return square_count

## read in data
forest: list[list] = []
for line in input():
    forest.append(list(line))

# Example usage
with measure_us("part 1"):
    forest_height = len(forest)
    forest_width = len(forest[0])

    total = 0
    for h in range(0, forest_height):
        for w in range(0,forest_width):
            char = forest[h][w]

            # we have a tree
            if char == '#':
                # find squares that have this as the top left corner
                total += get_squares(h, w, forest)


    print(f'1: total:{total}')






total = 0
square_cache = []
with measure_us("part 2"):
    for h in range(0, forest_height):
        for w in range(0,forest_width):
            char = forest[h][w]

            # we have a tree
            if char == '#':
                # find squares that have this as the top left corner
                total += get_squares2(h, w, forest, square_cache)


# 659 is too low
# 688 is too low
print(f'2: total:{total} // {len(square_cache)}')
