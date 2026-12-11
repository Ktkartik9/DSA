# Problem: Count Negative Numbers in a Sorted Matrix

# Method: Nested Matrix Scan

# Logic: 
            """Iterate over every row and column in grid and increment count
               whenever an element is negative (less than 0)"""


class Solution:
    def countNegatives(self, grid): 
        count = 0

        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] < 0:
                    count += 1
        return count
