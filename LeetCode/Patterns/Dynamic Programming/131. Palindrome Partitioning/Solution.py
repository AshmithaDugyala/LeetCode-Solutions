class Solution(object):
    def partition(self, s):
        """
        :type s: str
        :rtype: List[List[str]]
        """
        if len(s)==1:
            return [[s[0]]]
        sol=[[]]
        c=[]
        for i in s:
            c.append(i)
        sol=[c]
        a=[]
        b=s[0]
        ans=""
        for i in s:
            if i==b:
                ans+=i
                if len(ans)>1:
                    a.append(ans)
                    ans=""
                    sol=c,a
            else:
                b=i
                ans+=i
                a.append(ans)
        return sol

    