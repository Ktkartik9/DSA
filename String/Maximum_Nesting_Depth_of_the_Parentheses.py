# Problem: Maximum Nesting Depth of the Parentheses

# Method: Running Depth Counter

# Logic: 

          """Increment count on '(' and update max_count if it exceeds the current peak
             decrement count on ')' and return max_count"""



class Solution:
    def maxDepth(self, s): 
        count = 0
        max_count = 0

        for i in s:
            if i == '(':
                count += 1

                if count > max_count:
                    max_count = count

            elif i == ')':
                count -= 1

        return max_count
