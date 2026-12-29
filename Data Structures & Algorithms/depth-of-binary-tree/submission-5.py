# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        height=0
        Q=deque()
        Q.append(root)
        while len(Q)!=0:
            height+=1
            for _ in range(len(Q)):
                node=Q.popleft()
                if node.left is not None:
                   Q.append(node.left)
                if node.right is not None:
                   Q.append(node.right)
        return height
                
            
            
            

        