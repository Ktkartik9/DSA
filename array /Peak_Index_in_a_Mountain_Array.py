# Problem: Peak Index in a Mountain Array

# Method: Binary Search on Slope

# Logic: 
              """Binary search using mid and mid + 1 if arr[mid] < arr[mid + 1]
                 the peak is to the right (left = mid + 1) otherwise at or before 
                 mid (right = mid) converging on the peak index"""


class Solution:
    def peakIndexInMountainArray(self, arr):
        left = 0
        right = len(arr) - 1

        while left < right:
            mid = (left + right) // 2

            if arr[mid] < arr[mid + 1]:
                left = mid + 1
            else:
                right = mid


        return left
