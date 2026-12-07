class Solution(object):
    def backspaceCompare(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        a1=[]
        for i in range(len(s)):
            if s[i]=="#":
                if len(a1)>0:
                    a1.pop()
            else:
                a1.append(s[i])
        b1=[]
        for j in range(len(t)):
            if s[j]=="#":
                if len(b1)>0:
                    b1.pop()
            else:
                b1.append(s[j])
        c="".join(a1)
        d="".join(b1)
        if c==d:
            return True
        else:
            return False
        
    