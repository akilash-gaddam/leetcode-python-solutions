# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        temp=head
        a=[]
        while temp:
            a.append(temp.val)
            temp=temp.next
        l=0
        r=len(a)-1
        s=0
        ms=0
        while(l<=r):
            s=a[l]+a[r]
            ms=max(ms,s)
            l+=1
            r-=1
        return ms


        