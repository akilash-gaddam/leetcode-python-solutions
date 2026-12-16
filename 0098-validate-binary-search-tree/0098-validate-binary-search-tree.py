# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        return self.check(root,None,None)
    def check(self,root,minNode:None,maxNode:None):
        if root is None:
            return True
        if minNode and root.val <= minNode.val:
            return False
        if maxNode and root.val >= maxNode.val:
            return False
        return self.check(root.left,minNode,root) and self.check(root.right,root,maxNode)
        