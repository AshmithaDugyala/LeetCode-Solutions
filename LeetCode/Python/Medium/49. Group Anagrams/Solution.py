class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        d={}
        for i in strs:
            a=''.join(sorted(i))
            
            if a in d:
                d[a].append(i)
            else:
                d[a]=[i]
        return list(d.values())
            