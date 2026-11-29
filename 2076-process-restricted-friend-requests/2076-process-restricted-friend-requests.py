class Solution:
    def friendRequests(self, n, restrictions, requests):
        parent = list(range(n))
        rank = [0] * n

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rx = find(x)
            ry = find(y)

            if rx == ry:
                return

            if rank[rx] < rank[ry]:
                parent[rx] = ry
            elif rank[rx] > rank[ry]:
                parent[ry] = rx
            else:
                parent[ry] = rx
                rank[rx] += 1

        result = []

        for u, v in requests:
            ru = find(u)
            rv = find(v)

            if ru == rv:
                result.append(True)
                continue

            valid = True

            for x, y in restrictions:
                rx = find(x)
                ry = find(y)

                if (rx == ru and ry == rv) or (rx == rv and ry == ru):
                    valid = False
                    break

            if valid:
                union(ru, rv)
                result.append(True)
            else:
                result.append(False)

        return result