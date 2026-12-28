class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark the range lit by each working bulb
        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        ans = active = dark = 0

        # Count consecutive dark positions
        for i in range(n):
            active += diff[i]
            if active:
                ans += (dark + 2) // 3
                dark = 0
            else:
                dark += 1

        return ans + (dark + 2) // 3