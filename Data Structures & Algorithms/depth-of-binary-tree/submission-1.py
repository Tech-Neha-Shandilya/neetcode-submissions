# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        height=0
        de_queue=deque()
        if root is None:
            return 0
        de_queue.append(root)
        while len(de_queue)!=0:
            height+=1
            for _ in range(len(de_queue)):
                c=de_queue.popleft()
                if c.left is not None:
                    de_queue.append(c.left)
                if c.right is not None:
                    de_queue.append(c.right)
        return height
