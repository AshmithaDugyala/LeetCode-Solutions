class Solution:
    def longestPrefix(self, s: str) -> str:
        a = []
        b = []
        lenn = 0
        j = 0

        for i in range(len(s)-1):
            c = s[j:i+1]
            a.append(c)

        for i in range(len(s)-1):
            c = s[len(s)-i-1:]
            b.append(c)

        for k in range(len(a)):
            if a[k] == b[k] and len(a[k]) > lenn:
                lenn = len(a[k])

        return s[:lenn]