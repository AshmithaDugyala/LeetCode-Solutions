# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        a=[]
        curr=head
        while curr:
            a.append(curr)
            curr=curr.next
        for i in range(0,len(a)-k+1,k):
            left=i
            right=i+k-1
            while left < right:
                temp=a[left].val
                a[left].val=a[right].val
                a[right].val=temp
                left+=1
                right-=1
        return head
