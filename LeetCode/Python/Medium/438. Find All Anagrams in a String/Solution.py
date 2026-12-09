class Solution(object):
    def findAnagrams(self, s, p):
        c=[]
        k=len(p)
        i=0
        while (i<len(s)-1):
            a=s[i:i+k]
            if sorted(a)==sorted(p):
                c.append(i)
            i+=1
        return c

