# Problem: Number of Lines To Write String

# Method: Greedy Line Packing & Width Tracking

# Logic: 
            """Start on line 1 with width 0 for each character look up its width we wrap to 
               a new line (l+=1 , w=we) if adding it exceeds 100 or add we to w then return [l, w]"""


class Solution:
    def numberOfLines(self,widths,s):
        l = 1
        w = 0

        for ch in s:
            we = widths[ord(ch) - ord('a')]
            if w + we > 100:
                l += 1
                w = we
            else:
                w += we

        return [l, w]
