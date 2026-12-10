# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        """
        :type head: Optional[ListNode]
        :type left: int
        :type right: int
        :rtype: Optional[ListNode]
        """
        arr=[]
        temp=head
        while temp:
            arr.append(temp.val)
            temp=temp.next
        arr=arr[:left-1]+arr[left-1:right][::-1]+arr[right:]
        dummy=ListNode(0)
        head1=dummy
        temp=head1
        for i in arr:
            temp.next=ListNode(i)
            temp=temp.next
        return head1.next
            


