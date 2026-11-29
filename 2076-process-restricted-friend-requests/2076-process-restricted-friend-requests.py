class Solution:
    def friendRequests(self, n, restrictions, requests):

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rootX = find(x)
            rootY = find(y)

            if rootX != rootY:
                parent[rootY] = rootX

        result = []

        for u, v in requests:

            rootU = find(u)
            rootV = find(v)

            # Already same group
            if rootU == rootV:
                result.append(True)
                continue

            # Check all restrictions
            valid = True

            for x, y in restrictions:

                rootX = find(x)
                rootY = find(y)

                # Would merging u and v violate restriction?
                if (rootX == rootU and rootY == rootV) or \
                   (rootX == rootV and rootY == rootU):

                    valid = False
                    break

            if valid:
                union(rootU, rootV)
                result.append(True)
            else:
                result.append(False)

        return result      