from collections import deque

class Solution:
    def minimumCost(self, nums, cost, k):
        n = len(nums)

        pn = [0] * (n + 1)
        pc = [0] * (n + 1)

        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]

        INF = float('inf')
        prev = [INF] * (n + 1)
        prev[0] = 0

        ans = INF

        for t in range(1, n + 1):
            curr = [INF] * (n + 1)
            hull = deque()

            for i in range(t, n + 1):
                j = i - 1

                if prev[j] != INF:
                    m = -pc[j]
                    b = prev[j]

                    while len(hull) >= 2:
                        m1, b1 = hull[-2]
                        m2, b2 = hull[-1]

                        if (b2 - b1) * (m2 - m) >= (b - b2) * (m1 - m2):
                            hull.pop()
                        else:
                            break

                    hull.append((m, b))

                x = pn[i] + k * t

                while len(hull) >= 2:
                    m1, b1 = hull[0]
                    m2, b2 = hull[1]

                    if m1 * x + b1 >= m2 * x + b2:
                        hull.popleft()
                    else:
                        break

                m, b = hull[0]
                curr[i] = x * pc[i] + m * x + b

            ans = min(ans, curr[n])
            prev = curr

        return ans