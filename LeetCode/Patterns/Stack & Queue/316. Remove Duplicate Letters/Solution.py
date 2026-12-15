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
            # print(i)
            if (stack and stack[-1]==i )or  i in seen:
                d[i]-=1
                continue
            while stack and stack[-1]>i and d[stack[-1]]>1:
                val=stack.pop()
                d[val]-=1
                seen.remove(val) 
                # print("-----",val)
            if i not in seen:
                stack.append(i)
                seen.add(i)
            # print(stack,d)
        return "".join(stack)