from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)
        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]

        dp = [0] * (n + 1)

        def value(j: int, x: int) -> int:
            return dp[j] + prefix_nums[j] * (k + x)

        def bad(l1: int, l2: int, l3: int, x: int) -> bool:
            return ((value(l2, x) - value(l1, x)) * (prefix_nums[l3] - prefix_nums[l1]) >=
                    (value(l3, x) - value(l1, x)) * (prefix_nums[l2] - prefix_nums[l1]))

        hull = [0]
        head = 0

        for i in range(1, n + 1):
            x = prefix_cost[i]
            while head + 1 < len(hull) and value(hull[head + 1], x) <= value(hull[head], x):
                head += 1
            best = value(hull[head], x)
            dp[i] = best - prefix_nums[i] * (k + x)

            while len(hull) - head >= 2 and bad(hull[-2], hull[-1], i, x):
                hull.pop()
            if head > 0 and len(hull) - head == 1 and bad(hull[-1], i, i, x):
                hull.pop()
            hull.append(i)
            if head > 0:
                hull = hull[head:]
                head = 0

        return dp[n]