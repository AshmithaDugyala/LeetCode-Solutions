# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        """
        
        if head is None:
            return None
        if head.next is None:
            return head
        curr=head
        while curr and curr.next:
            temp=curr.val
            curr.val=curr.next.val
            curr.next.val=temp

            curr=curr.next.next
        return head"""
        if head is None or head.next is None:
            return head

        curr = head

        while curr and curr.next:
            temp = curr.val
            curr.val = curr.next.val
            curr.next.val = temp

            curr = curr.next.next

        return head
        
        