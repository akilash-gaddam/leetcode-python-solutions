# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        temp=root
        if temp is None:
            return None
        if temp.val == val:
            return temp
        if temp.val > val:
            return self.searchBST(temp.left,val)
        else:
            return self.searchBST(temp.right,val)
        