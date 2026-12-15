# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        l=root
        r=root
        lh=0
        rh=0
        while l:
            lh+=1
            l=l.left
        while r:
            rh+=1
            r=r.right
        if rh == lh:
            return (2**lh) - 1
        return 1+ self.countNodes(root.left) + self.countNodes(root.right)