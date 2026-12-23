class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = {}
        total = 0

        for i, c in enumerate(s):
            total += (i - last.get(c, -1)) * (n - i)
            last[c] = i

        return total