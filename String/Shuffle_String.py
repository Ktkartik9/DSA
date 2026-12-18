# Problem: Shuffle String

# Method: Index Lookup Reconstruction

# Logic:   
      """For each target index j from 0 to len(indices) - 1 locate its position in indices 
         via indices.index(j) and append the corresponding character from s to ans"""

class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        ans = ''
        for j in range(len(indices)):
            ans += s[indices.index(j)]

        return ans

        
