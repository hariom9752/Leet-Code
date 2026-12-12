
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        n = len(nums)
        limit = 100000

        pairs = [
            nums[0] * nums[1],
            nums[0] * nums[-1],
            nums[-2] * nums[-1]
        ]

        ans = max(abs(x) for x in pairs) * limit

        if n >= 4:
            ans = max(
                ans,
                nums[-1] * nums[-2] * nums[-3],
                nums[0] * nums[1] * nums[-1]
            )

        return ans
