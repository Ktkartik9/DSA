# Problem: Same Tree

# Method: Recursive Depth-First Search

# Logic: 

          """Return True if both nodes are None False if only one is None or their values differ
             and recursively check both left and right subtrees"""


class Solution:
    def isSameTree(self, p, q):
        if not p and not q:
            return True
        if not p or not q:
            return False
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
