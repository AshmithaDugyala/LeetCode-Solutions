class Solution(object):
    def removeDuplicateLetters(self, s):
        """
        :type s: str
        :rtype: str
        """
        stack=[]
        d={}
        seen=set()
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        for i in s:
            while stack and stack[-1]>=i and d[stack[-1]]>1 an:
                val=stack.pop()
                d[val]-=1
                
                seen.remove(val) 
            if i not in seen:
                stack.append(i)
                seen.add(i)
        return "".join(stack)