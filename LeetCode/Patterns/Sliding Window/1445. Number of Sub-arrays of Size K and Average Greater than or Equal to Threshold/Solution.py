class Solution(object):
    def numOfSubarrays(self, arr, k, threshold):
        s = 0
        count = 0

        for i in range(k):
            s += arr[i]

        if s // k >= threshold:
            count += 1

        for i in range(k, len(arr)):
            s += arr[i]
            s -= arr[i-k]

            if s / k >= threshold:
                count += 1

        return count