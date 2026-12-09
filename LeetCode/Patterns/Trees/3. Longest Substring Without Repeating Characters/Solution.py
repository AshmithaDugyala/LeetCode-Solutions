"""class Solution(object):
    def lengthOfLongestSubstring(self, s):
        a=""
        maxx=0
        left=0
        for i in range(len(s)):
            while s[i] in a:
                a=a[1:]
                left+=1
            a+=s[i]
            maxx=max(maxx,i-left+1)
        return maxx"""
class Solution:
    def lengthOfLongestSubstring(self, s):
        seen = set()
        left = 0
        longest = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1
            seen.add(s[right])
            longest = max(longest, right-left+1)
        return longest