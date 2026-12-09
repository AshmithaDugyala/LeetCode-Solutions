class Solution(object):
    def checkInclusion(self, s1, s2):

        if len(s1) > len(s2):
            return False

        count1 = [0] * 26
        count2 = [0] * 26

        for ch in s1:
            count1[ord(ch) - ord('a')] += 1

        k = len(s1)

        for i in range(k):
            count2[ord(s2[i]) - ord('a')] += 1

        if count1 == count2:
            return True

        for j in range(k, len(s2)):

            # Add right character
            count2[ord(s2[j]) - ord('a')] += 1

            # Remove left character
            count2[ord(s2[j-k]) - ord('a')] -= 1

            if count1 == count2:
                return True

        return False