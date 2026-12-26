# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        de_queue=deque()
        hight=0
        if root is not None:
            de_queue.append(root)
        while len(de_queue)!=0:
            hight+=1
            for _ in range(len(de_queue)):
                node=de_queue.popleft()
                if node.left is not None:
                    de_queue.append(node.left)
                if node.right is not None:
                    de_queue.append(node.right)
        return hight





        