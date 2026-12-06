# Problem: Minimum Subsequence in Non-Increasing Order

# Method: Greedy Selection & Descending Sort

# Logic: 
              """Sort nums descending move elements one by one from the remaining total(total)
                 into the subsequence sum(ans) until ans is strictly greater than total"""

class Solution:
    def minSubsequence(self, nums): 

        nums.sort(reverse=True)
        total  = sum(nums)
        arr = []
        ans = 0

        for i in nums:
            ans += i
            arr.append(i)
            total -= i
        
            if ans > total:
                return arr

        

