# Problem: Element Appearing More Than 25% In Sorted Array

# Method: Consecutive Run Counting

# Logic: 

          """Track consecutive identical elements in sorted arr using count and return arr[i]
             as soon as count exceeds len(arr) // 4 (strictly greater than 25%)"""


class Solution:
    def findSpecialInteger(self, arr):
        n = len(arr) // 4
        count = 1

        if len(arr) == 1:
            return arr[0]

        for i in range(1, len(arr)):
            if arr[i] == arr[i-1]:
                count += 1
            else:
                count = 1

            if count > n:
                return arr[i]

        return arr[0]
