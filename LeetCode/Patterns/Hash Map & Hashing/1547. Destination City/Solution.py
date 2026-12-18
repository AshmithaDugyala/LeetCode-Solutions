class Solution(object):
    def destCity(self, paths):
        """
        :type paths: List[List[str]]
        :rtype: str
        """
        starting =[]
        destination = []
        for path in paths:
            starting.append(path[0])
            destination.append(path[1])
        for i in destination:
            if i not in starting:
                return i
