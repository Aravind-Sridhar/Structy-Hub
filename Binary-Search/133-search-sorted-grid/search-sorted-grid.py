def search_sorted_grid(grid, target):
  grid_idx = find_grid_row(grid,target)
  if grid_idx == -1:
    return False
  else:
    return binary_search(grid,target,grid_idx)

def find_grid_row(grid,target):
  l,r=0, len(grid)-1

  while l<=r:
    mid=(l+r)//2

    if grid[mid][0] <= target <= grid[mid][-1]:
      return mid
    elif grid[mid][0]>target:
      r=mid-1
    else:
      l=mid+1
  return -1

def binary_search(grid,target,row):
  l,r = 0, len(grid[0])-1
  while l<=r:
    mid=(l+r)//2
    if grid[row][mid] ==target:
      return True
    elif grid[row][mid]>target:
      r=mid-1
    else:
      l=mid+1
  return False