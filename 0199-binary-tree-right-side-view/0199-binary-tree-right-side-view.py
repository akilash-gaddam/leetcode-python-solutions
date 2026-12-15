# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if root is None:
            return []
        queue=deque([root,None])
        arr=[]
        prev=None
        while queue:
            node=queue.popleft()
            if node is None:
                arr.append(prev.val)
                if queue:
                    queue.append(None)
            else:
                prev=node
                if node.left:
                    # arr.append(node.val)
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return arr
        