# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        queue=deque()
        queue.append(root)
        arr=[]
        while queue:
            node=queue.popleft()
            arr.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        arr.sort()
        return arr[k-1]

        
        
        