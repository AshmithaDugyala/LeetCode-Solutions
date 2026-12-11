# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        li=[]
        curr=head
        while curr:
            li.append(curr.val)
            curr = curr.next
        dici = {}
        for i in li:
            if i in dici:
                dici[i]+=1
            else:
                dici[i]=1
        h=[]
        for key,values in dici.items():
            if values==1:
                h.append(key)
        if not h:
            return None
        head = ListNode(h[0])
        temp = head
        for i in range(1,len(h)):
            temp.next = ListNode(h[i])
            temp = temp.next
        return head


      
