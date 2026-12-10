# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        arr=[]
        temp=head
        while temp:
            arr.append(temp.val)
            temp=temp.next
        i=0
        j=len(arr)-1
        maxx=0
        while (i<j):
            a=arr[i]+arr[j]
            maxx=max(maxx,a)
            i+=1
            j-=1
        return maxx