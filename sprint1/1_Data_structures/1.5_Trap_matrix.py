grid = [[0] * 3] * 3 
grid[0][0] = 1
print(grid) # [[1, 0, 0], [1, 0, 0], [1, 0, 0]]

# Имененный вариант
grid2 = [[0] * 3 for _ in range(3)]
grid2[0][0] = 1
print(grid2) # [[1, 0, 0], [0, 0, 0], [0, 0, 0]]

import copy
matrix = [[0, 0], [0, 0]]
copy_matrix = copy.copy(matrix)
matrix[0][0] = 1
print(matrix) # [[1, 0], [0, 0]]
print(copy_matrix) # [[1, 0], [0, 0]]

deep_copy_matrix = copy.deepcopy(matrix)
matrix[1][1] = 1
print(matrix) # [[1, 0], [0, 1]]
print(deep_copy_matrix) # [[1, 0], [0, 0]]