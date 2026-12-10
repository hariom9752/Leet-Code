
class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        mp = {}

        # Store each number and its index
        for i, num in enumerate(nums):
            mp[num] = i

        # Apply operations
        for old, new in operations:
            idx = mp[old]

            nums[idx] = new

            del mp[old]
            mp[new] = idx

        return nums
