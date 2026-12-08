class Solution(object):
    def powerfulIntegers(self, x, y, bound):
        """
        :type x: int
        :type y: int
        :type bound: int
        :rtype: List[int]
        """
        l=[]
        i=0
        while x**i<=bound:
            j=0
            while y**j<=bound:
                c=x**i+y**j
                if c<=bound and c not in l:
                    l.append(c)
                j+=1
                if y==1:
                    break
            i+=1
            if x==1:
                break
        return sorted(l)