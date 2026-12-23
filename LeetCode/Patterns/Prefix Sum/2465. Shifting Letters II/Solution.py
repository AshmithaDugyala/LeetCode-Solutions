class Solution(object):
    def shiftingLetters(self, s, shifts):
        """
        :type s: str
        :type shifts: List[List[int]]
        :rtype: str
        """
        n=len(s)
        a=[0]*(n+1)
        for i in range(len(shifts)):
            start=shifts[i][0]
            end=shifts[i][1]
            direction=shifts[i][2]
            if direction==1:
                a[start]+=1
                a[end+1]-=1
            else:
                a[start]-=1
                a[end+1]+=1
        ans=""
        count=0
        for i in range(n):
            count+=a[i]
            x=(ord(s[i])-ord('a')+count)%26
            ans+=chr(x+ord('a'))
        return ans                
                