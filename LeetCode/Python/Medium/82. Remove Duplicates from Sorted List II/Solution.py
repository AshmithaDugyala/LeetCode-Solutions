
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        l1=[]
        curr=head
        while curr:
            l1.append(curr.val)
            curr=curr.next
        d={}
        for i in l1:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        a=[]
        for key,values in d.items():
            if values==1:
                a.append(key)
        if not a:
            return None
        head=ListNode(a[0])
        temp=head
        for i in range(1,len(a)):
            temp.next=ListNode(a[i])
            temp=temp.next
        return head

            