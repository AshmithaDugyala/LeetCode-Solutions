class Solution(object):
    def findRepeatedDnaSequences(self, s):
        """
        :type s: str
        :rtype: List[str]
        """
        d={}
        k=10
        i=0
        j=0
        a=""
        l=[]
        while (i<len(s)):
            a+=s[i]
            if i-j+1==k:
                if a in d:
                    if d[a]==1:
                        l.append(a)
                    d[a]+=1
                else:
                    d[a]=1
                a=a[1:]
                j+=1
            i+=1
        print(d)
        
        return l
        