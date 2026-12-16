# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        queue=deque()
        queue.append(root)
        level=0
        if not root:
            return 0



        while queue:
            level+=1
            n=len(queue)
            for i in range(n):
                node=queue.popleft()
                if node.left is None and node.right is None:
                    return level
                if node.left is not None:
                    queue.append(node.left)
                if node.right is not None:
                    queue.append(node.right)

            

        