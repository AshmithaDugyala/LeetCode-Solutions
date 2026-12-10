# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        while prev.next and prev.next.next:
            slow = prev.next
            fast = slow.next

            slow.next = fast.next
            fast.next = slow
            prev.next = fast

            prev = slow

        return dummy.next

        