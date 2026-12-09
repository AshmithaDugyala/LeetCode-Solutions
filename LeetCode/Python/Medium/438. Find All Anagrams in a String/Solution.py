class Solution(object):
    def findAnagrams(self, s, p):
        c=[]
        k=len(p)
        for i in range(len(s)):
            a=s[i:i+k]
            if sorted(a)==sorted(p):
                c.append(i)
        return c

