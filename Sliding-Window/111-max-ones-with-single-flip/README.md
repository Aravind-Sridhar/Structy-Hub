## max ones with single flip

Write a function that takes in a string containing only '0's and '1's. The function should return the length of the longest consecutive streak of '1's possible if you are allowed to change at most one '0' into a '1'.

#### test_00:

```python
max_ones_with_single_flip("10110110") # -> 5
# flipping the second 0 will give us the longest streak of 1s
```

#### test_01:

```python
max_ones_with_single_flip("011101101111") # -> 7
```

#### test_02:

```python
max_ones_with_single_flip("111") # -> 3
```

#### test_03:

```python
max_ones_with_single_flip("01101") # -> 4
```

#### test_04:

```python
max_ones_with_single_flip("10110111011110111011111") # -> 9
```
