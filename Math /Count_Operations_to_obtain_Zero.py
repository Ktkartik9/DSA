# Problem: Count Operations to Obtain Zero

# Method: Euclidean Subtraction Loop

# Logic: 

            """While both numbers are non-zero subtract the smaller from the 
               larger and increment count until either becomes 0"""


class Solution:
    def countOperations(self, num1, num2): 
        count = 0
        while num1 != 0 and num2 != 0:
            if num1 > num2:
                num1 -= num2
            else:
                num2 -= num1

            count += 1

        return count
