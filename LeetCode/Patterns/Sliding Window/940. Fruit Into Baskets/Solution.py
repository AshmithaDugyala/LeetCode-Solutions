class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        count = {}
        left = 0
        ans = 0

        for right in range(len(fruits)):
            if fruits[right] not in count:
                count[fruits[right]] = 0

            count[fruits[right]] += 1

            while len(count) > 2:
                count[fruits[left]] -= 1

                if count[fruits[left]] == 0:
                    del count[fruits[left]]

                left += 1

            ans = max(ans, right - left + 1)

        return ans