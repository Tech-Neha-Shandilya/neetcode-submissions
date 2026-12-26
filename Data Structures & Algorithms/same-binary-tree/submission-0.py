# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # 1. Both empty -> same
        if p is None and q is None:
            return True
        
        # 2. Only one is empty, or values differ -> not same
        if p is None or q is None or p.val != q.val:
            return False
            
        L=self.isSameTree(p.left,q.left) 
        R=self.isSameTree(p.right,q.right) 
        
        return L and R
        