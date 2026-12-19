# Problem: Clear Digits

# Method: Stack Simulation

# Logic: 

      """Scan s with a stack ans push letters pop the last kept letter
         whenever a digit is encountered then join ans into the resulting string"""

class Solution:
    def clearDigits(self, s: str) -> str:

        ans =[]
        for i in s:
            if i.isdigit():
                ans.pop()
            else:
                ans.append(i)

        return ''.join(ans)

