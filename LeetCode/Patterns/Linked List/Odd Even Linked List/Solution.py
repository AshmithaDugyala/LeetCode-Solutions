# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        if head and head.next is None:
            return head
        dummy1=ListNode(0)
        dummy2=ListNode(0)
        temp1=dummy1
        temp2=dummy2
        i=1
        while head:
            if i%2==1:
                temp1.next=head
                temp1=temp1.next
            else:
                temp2.next=head
                temp2=temp2.next
            head=head.next
            i+=1
        temp2.next=None
        temp1.next=dummy2.next
        return dummy1.next
