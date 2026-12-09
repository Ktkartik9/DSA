Problem: Bitwise AND of Numbers Range

Method: Brian Kernighan Bit Clearing

Logic: 

      """While left < right clear the lowest set bit of right using right & (right - 1)
         until right is less than or equal to left isolating the common prefix bits"""


class Solution:
    def rangeBitwiseAnd(self, left,right):
 
        while left < right:
            right &= (right-1)
        return right
