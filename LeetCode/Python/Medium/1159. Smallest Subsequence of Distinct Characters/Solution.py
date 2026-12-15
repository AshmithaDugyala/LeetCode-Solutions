class Solution(object):
    def smallestSubsequence(self, s):
        """
        :type s: str
        :rtype: str
        """
        seen=set()
        stack=[]
        d={}
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in s:
            if stack and stack[-1]==i and i not in seen:
                d[i]-=1
                continue
            while stack and stack[-1]>i and d[stack[-1]]>1:
                val=stack.pop()
                d[val]-=1
                seen.remove(val)
            if i not in seen:
                stack.append(i)
                seen.add(i)
        return "".join(stack)