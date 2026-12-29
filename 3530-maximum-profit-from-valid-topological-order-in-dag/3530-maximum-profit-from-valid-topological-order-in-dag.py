import numpy as np

class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # pre[v] = bitmask of nodes that must come before v
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        # size[mask] = number of set bits in mask
        size = np.zeros(1, dtype=np.int8)
        for _ in range(n):
            size = np.concatenate((size, size + 1))

        dp = np.full(1 << n, -1, dtype=np.int32)
        dp[0] = 0

        for k in range(n):
            masks = np.flatnonzero(size == k)
            masks = masks[dp[masks] >= 0]  # keep reachable states only

            for v in range(n):
                bit = 1 << v
                # v is not yet used and all its prerequisites are
                src = masks[(masks & (bit | pre[v])) == pre[v]]
                dst = src | bit
                dp[dst] = np.maximum(dp[dst], dp[src] + score[v] * (k + 1))

        return int(dp[-1])