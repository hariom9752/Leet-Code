
class Solution:
    def minOperations(self, nums: List[int]) -> int:
        from collections import deque

        n = len(nums)
        pos = nums.index(0)

        dist = [[-1] * n for _ in range(2)]
        q = deque([(0, 0)])
        dist[0][0] = 0

        while q:
            direction, shift = q.popleft()
            d = dist[direction][shift]

            next_shift = (shift + 1) % n

            if dist[direction][next_shift] == -1:
                dist[direction][next_shift] = d + 1
                q.append((direction, next_shift))

            next_direction = 1 - direction
            next_shift = (-shift) % n

            if dist[next_direction][next_shift] == -1:
                dist[next_direction][next_shift] = d + 1
                q.append((next_direction, next_shift))

        ans = float('inf')

        for i in range(n):
            if nums[(i + pos) % n] != i:
                break
        else:
            ans = min(ans, dist[0][pos])

        shift = n - 1 - pos

        for i in range(n):
            index = (i + shift) % n
            if nums[n - 1 - index] != i:
                break
        else:
            ans = min(ans, dist[1][shift])

        return -1 if ans == float('inf') else ans
