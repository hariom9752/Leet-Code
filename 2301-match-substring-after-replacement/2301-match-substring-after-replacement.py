
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        mp = {}

        for old, new in mappings:
            if old not in mp:
                mp[old] = set()
            mp[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            ok = True

            for j in range(m):
                if s[i + j] == sub[j]:
                    continue

                if sub[j] not in mp or s[i + j] not in mp[sub[j]]:
                    ok = False
                    break

            if ok:
                return True

        return False
