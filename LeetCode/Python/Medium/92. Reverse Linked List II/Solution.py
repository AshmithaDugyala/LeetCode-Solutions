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
        l=head
        for i in range(1,left):
            l=l.next
            print(l)
        r=head
        for i in range(1,right):
            r=r.next
        temp=l.val
        l.val=r.val
        r.val=temp
        return head