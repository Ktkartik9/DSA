# Problem: Decompress Run-Length Encoded List

# Method: Pairwise Iteration & Expansion

# Logic: 
          """Step through nums by 2 to read frequency fre and value val pairs appending val fre times to ans"""


class Solution:
    def decompressRLElist(self, nums):
        ans = []

        for i in range(0,len(nums),2):
            fre = nums[i]
            val = nums[i+1]

            for j in range(fre):
                ans.append(val)

        return ans

        
