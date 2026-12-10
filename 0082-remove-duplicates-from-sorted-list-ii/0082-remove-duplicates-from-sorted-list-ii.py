# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        if not head:
            return None
        dummy=ListNode(0,head)
        prev=dummy
        temp1=head
        temp2=head.next
        while temp2:
            if temp1.val!=temp2.val:
                prev=temp1
                temp1=temp2
                temp2=temp2.next
            elif temp1.val==temp2.val:
                while temp2 and temp1.val==temp2.val:
                    temp2=temp2.next
                prev.next=temp2
                temp1=temp2
                if temp2:
                    temp2=temp2.next
        return dummy.next
