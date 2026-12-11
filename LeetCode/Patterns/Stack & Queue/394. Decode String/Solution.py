class Solution(object):
    def decodeString(self, s):
        """
        :type s: str
        :rtype: str
        """
        
        stack=[]
        ans=""
        num=0
        for i in s:
            if i.isdigit():
                num = num * 10 + int(i)
            elif i == '[':
                stack.append((ans, num))
                ans = ""
                num = 0

            elif i == ']':
                prev, n = stack.pop()
                ans = prev + ans * n

            else:
                ans += i
        return ans
