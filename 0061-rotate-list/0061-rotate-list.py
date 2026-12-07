# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        if k == 0 or not head or not head.next:
            return head

        l = 1
        temp = head
        while temp.next:
            l += 1
            temp = temp.next

        k = k % l
        if k == 0:
            return head

        fast = head
        for i in range(l - k - 1):
            fast = fast.next

        temp1 = fast.next
        fast.next = None
        temp.next = head
        head = temp1

        return head