class Solution:
    def subArrayRanges(self, nums):
        n = len(nums)

        def calculate(is_max):
            stack = []
            total = 0

            for i in range(n + 1):
                while stack and (
                    i == n or
                    (nums[stack[-1]] < nums[i] if is_max
                     else nums[stack[-1]] > nums[i])
                ):
                    j = stack.pop()
                    k = stack[-1] if stack else -1
                    total += nums[j] * (j - k) * (i - j)

                stack.append(i)

            return total

        return calculate(True) - calculate(False)