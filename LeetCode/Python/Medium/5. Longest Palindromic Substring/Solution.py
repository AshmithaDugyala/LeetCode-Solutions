class Solution:
    def longestPalindrome(self, s: str) -> str:
        a=""
        for i in range(len(s)):
            temp=""
            for j in range(i,len(s)):
                    temp+=s[j]
                    if temp==temp[::-1]:
                        if len(temp)>len(a):
                            a=temp
        return a
                 