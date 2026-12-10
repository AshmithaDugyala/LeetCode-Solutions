# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        l = []
        curr = head

        while curr:
            l.append(curr)
            curr = curr.next

        while left < right:
            temp = l[left-1].val
            l[left-1].val = l[right-1].val
            l[right-1].val = temp

            left += 1
            right -= 1

        return head