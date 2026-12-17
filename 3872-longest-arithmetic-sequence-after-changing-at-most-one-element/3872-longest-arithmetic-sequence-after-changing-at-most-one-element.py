
class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)

        if n <= 3:
            return n

        diff = [nums[i + 1] - nums[i] for i in range(n - 1)]

        left = [1] * (n - 1)
        right = [1] * (n - 1)

        for i in range(1, n - 1):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if diff[i] == diff[i + 1]:
                right[i] = right[i + 1] + 1

        ans = min(n, max(left) + 2)

        for i in range(1, n - 1):
            total = nums[i + 1] - nums[i - 1]

            if total % 2 == 0:
                d = total // 2

                l = 0
                r = 0

                if i >= 2 and diff[i - 2] == d:
                    l = left[i - 2]

                if i + 1 < n - 1 and diff[i + 1] == d:
                    r = right[i + 1]

                ans = max(ans, l + r + 3)

        return min(n, ans)
