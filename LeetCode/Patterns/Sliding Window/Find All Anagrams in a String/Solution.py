class Solution(object):
    def findAnagrams(self, s, p):
        c=[]
        k=len(p)
        for i 
            a=s[i:i+k]
            if sorted(a)==sorted(p):
                c.append(i)
        return c

