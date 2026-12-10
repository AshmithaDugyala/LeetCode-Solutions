# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        """
        :type head: Optional[ListNode]
        :type n: int
        :rtype: Optional[ListNode]
        """
        c=0
        temp=head
        while temp:
            c+=1
            temp=temp.next
        temp=head
        if c==n:
            return head.next
        for i in range(c-n-1):
            temp=temp.next
        temp.next=temp.next.next
        return head
