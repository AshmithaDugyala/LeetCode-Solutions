class Solution(object):
    def compareVersion(self, version1, version2):
        """
        :type version1: str
        :type version2: str
        :rtype: int
        """
        a=version1.split(".")
        b=version2.split(".")
        n=max(len(a),len(b))
        for i in range(n):
            if i<len(a):
                x=int(a[i])
            else:
                x= 0
            if i<len(b):
                y=int(b[i])
                
            else:
                y=0
            if x > y:
                return 1
            elif x < y:
                return -1
        return 0
        
