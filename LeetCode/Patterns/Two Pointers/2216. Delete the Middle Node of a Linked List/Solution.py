# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteMiddle(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        c=0
        temp=head
        #if head.next is None:
           # return None
        while temp:
            c+=1
            temp=temp.next
        temp=head
        for i in range(c//2-1):
            temp=temp.next
        temp.next=temp.next.next
        return head
    