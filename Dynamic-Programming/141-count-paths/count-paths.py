def count_paths(grid):
  return _count_paths(grid,0,0, {})

def _count_paths(grid,r,c, seen):
  pos = (r,c)
  if pos in seen:
    return seen[pos]
  
  if r == len(grid) or c == len(grid[0]) or grid[r][c]=='X':
    return 0

  if r == len(grid)-1 and c == len(grid[0])-1:
    return 1
  
  down = _count_paths(grid, r+1,c, seen)
  right = _count_paths(grid, r, c+1, seen)

  memo[pos] = down+right

  return memo[pos]