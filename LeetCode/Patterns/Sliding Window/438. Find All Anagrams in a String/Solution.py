class Solution(object):
    def findAnagrams(self, s, p):
        c = []
        k = len(p)

        if k > len(s):
            return c

        a = [0] * 26
        b = [0] * 26

        for i in range(k):
            a[ord(p[i]) - ord('a')] += 1
            b[ord(s[i]) - ord('a')] += 1

        if a == b:
            c.append(0)

        for i in range(k, len(s)):
            b[ord(s[i-k]) - ord('a')] -= 1
            b[ord(s[i]) - ord('a')] += 1

            if a == b:
                c.append(i-k+1)

        return c