# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rangeSumBST(self, root: TreeNode | None, low: int, high: int) -> int:
        if root is None:
            return 0
        queue=deque([root])
        s=0
        while queue:
            node=queue.popleft()
            if low<=node.val<=high:
                s+=node.val
            if node.left is not None and node.val > low:
                queue.append(node.left)
            if node.right is not None and node.val < high:
                queue.append(node.right)
        return s

        
        