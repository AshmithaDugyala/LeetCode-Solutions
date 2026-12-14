class Solution(object):
    def validStrings(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        a=[]
        def generate(n,s):
            if len(s)==n:
                a.append(s)
                return
            generate(n,s+"1")
            if s=="" or s[-1]!="0":
                 generate(n,s+"0") 
        generate(n,"")
        return a
