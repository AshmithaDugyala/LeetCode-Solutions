# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        """
        :type lists: List[Optional[ListNode]]
        :rtype: Optional[ListNode]
        """
        nums=[]
        for head in lists:
            while head:
                nums.append(head.val)
                head=head.next
        nums.sort()
        dummy=ListNode(0)
        curr=dummy
        for num in nums:
            curr.next=ListNode(num)
            curr=curr.next
        return dummy.next
