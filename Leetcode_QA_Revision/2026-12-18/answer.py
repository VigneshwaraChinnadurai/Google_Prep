from typing import List

class Solution:
def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
n = len(nums)
prefix_nums = [0] * (n + 1)
prefix_cost = [0] * (n + 1)
for i in range(n):
prefix_nums[i + 1] = prefix_nums[i] + nums[i]
prefix_cost[i + 1] = prefix_cost[i] + cost[i]