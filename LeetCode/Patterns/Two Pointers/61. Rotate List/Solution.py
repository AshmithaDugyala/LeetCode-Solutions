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
        if head is None or head.next is None:
            return head

        l = []
        curr = head

        while curr:
            l.append(curr)
            curr = curr.next

        n = len(l)
        k = k % n
        if k == 0:
            return head
        l[-1].next = head
        l[n-k-1].next = None
        return l[n-k]