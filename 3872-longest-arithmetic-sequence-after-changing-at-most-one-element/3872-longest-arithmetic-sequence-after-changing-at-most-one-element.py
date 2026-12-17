class Solution:
    def longestArithmetic(self, nums):
        n = len(nums)
        m = n - 1

        diff = [nums[i+1] - nums[i] for i in range(m)]

        left = [1] * m
        right = [1] * m

        for i in range(1, m):
            if diff[i] == diff[i-1]:
                left[i] = left[i-1] + 1

        for i in range(m-2, -1, -1):
            if diff[i] == diff[i+1]:
                right[i] = right[i+1] + 1

        ans = max(left) + 1

        # Replace first element
        ans = max(ans, right[1] + 2)

        # Replace last element
        ans = max(ans, left[m-2] + 2)

        # Replace middle element
        for k in range(1, n-1):
            l = 0
            r = 0

            gap = nums[k+1] - nums[k-1]

            if gap % 2 == 0:
                d = gap // 2

                if k >= 2 and diff[k-2] == d:
                    l = left[k-2]

                if k+1 < m and diff[k+1] == d:
                    r = right[k+1]

                ans = max(ans, l + r + 3)

            if k >= 2:
                ans = max(ans, left[k-2] + 2)

            if k+1 < m:
                ans = max(ans, right[k+1] + 2)

        return min(ans, n)