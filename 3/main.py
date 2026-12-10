# read in our input file into a 2d matrix of characters
with open("3/input.txt", "r") as f:
    lines = f.readlines()
    matrix = [list(line.strip()) for line in lines]

# the matrix is a 2d array of # as trees, and . as open spaces.
# iterate through the matrix until we find the first '#'
def find_squares(matrix):
    square_count = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == '#':
                # found a tree; let's see how far away the next # is on this row
                for k in range(j + 1, len(matrix[i])):
                    if matrix[i][k] == '#':
                    # found the next tree; take the difference in the column indices to get the distance
                        distance = k - j
                        # now we can check to see if there's another tree below each of these two trees at the same distance
                        if i + distance < len(matrix) and matrix[i + distance][j] == '#' and matrix[i + distance][k] == '#':
                            square_count += 1
                        
    return square_count


print(find_squares(matrix))

def find_rotate_squares(matrix):
    square_count = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[i])):
            if matrix[i][j] == '#':
               # now we start searching for potential squares, radiating from the current tree. Try every edge vector (dx, dy) with dx >= 1 and dy >= 0 from this tree. Each vector fixes the other three corners, so each square is counted once.
                for dx in range(1, len(matrix[i])):
                    for dy in range(0, len(matrix)):
                        # check if the other three corners are within bounds
                        if i + dy < len(matrix) and j + dx < len(matrix[i]) and i + dy + dx < len(matrix) and j + dx - dy >= 0:
                            if matrix[i][j] == '#' and matrix[i + dy][j + dx] == '#' and matrix[i + dy + dx][j + dx - dy] == '#' and matrix[i + dx][j - dy] == '#':
                                print(f"Found square with corners: ({i}, {j}), ({i + dy}, {j + dx}), ({i + dy + dx}, {j + dx - dy}), ({i + dx}, {j - dy})")
                                square_count += 1
                        
    return square_count/4

print(find_rotate_squares(matrix))