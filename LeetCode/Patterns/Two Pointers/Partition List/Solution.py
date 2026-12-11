# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        dummy1=ListNode(0)
        dummy2=ListNode(0)
        temp1=dummy1
        temp2=dummy2
        curr=head
        while curr:
            if curr.val<x:
                temp1.next=curr
                temp1=temp1.next
            else:
                temp2.next=curr
                temp2=temp2.next
            curr=curr.next
        temp2.next=None
        temp1.next=dummy2.next
        return dummy1.next