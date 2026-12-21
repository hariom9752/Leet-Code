from functools import lru_cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n, m = len(s1), len(s2)

        @lru_cache(maxsize=None)
        def dfs(i: int, j: int, diff: int) -> bool:
            if i == n and j == m:
                return diff == 0

            # diff == 0: both sides aligned
            if diff == 0:
                if i < n and s1[i].isdigit():
                    val = 0
                    for k in range(i, min(i + 3, n)):
                        if not s1[k].isdigit():
                            break
                        val = val * 10 + int(s1[k])
                        if dfs(k + 1, j, val):
                            return True
                    return False
                if j < m and s2[j].isdigit():
                    val = 0
                    for k in range(j, min(j + 3, m)):
                        if not s2[k].isdigit():
                            break
                        val = val * 10 + int(s2[k])
                        if dfs(i, k + 1, -val):
                            return True
                    return False
                if i < n and j < m and s1[i] == s2[j]:
                    return dfs(i + 1, j + 1, 0)
                return False

            # diff > 0: s1 is ahead, s2 must consume
            if diff > 0:
                if j == m:
                    return False
                if s2[j].isdigit():
                    val = 0
                    for k in range(j, min(j + 3, m)):
                        if not s2[k].isdigit():
                            break
                        val = val * 10 + int(s2[k])
                        if dfs(i, k + 1, diff - val):
                            return True
                    return False
                return dfs(i, j + 1, diff - 1)

            # diff < 0: s2 is ahead, s1 must consume
            if i == n:
                return False
            if s1[i].isdigit():
                val = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        return True
                return False
            return dfs(i + 1, j, diff + 1)

        return dfs(0, 0, 0)