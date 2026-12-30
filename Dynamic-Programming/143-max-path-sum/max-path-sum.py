def max_path_sum(grid):
  return traverse(grid,0,0, {})


def traverse(grid, r, c, seen):
  pos = (r,c)
  if pos in seen:
    return seen[pos]
  down,rght = 0,0
  if r == len(grid) or c == len(grid[0]):
    return -float('inf')

  if r == len(grid)-1 and c== len(grid[0])-1:
    return grid[r][c]

  down += traverse(grid, r+1, c)
  rght += traverse(grid, r,c+1)
  
  return grid[r][c]+ max(down,rght)