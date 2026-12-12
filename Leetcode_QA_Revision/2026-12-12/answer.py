from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums_sorted = sorted(nums, key=abs, reverse=True)
        a, b = nums_sorted[0], nums_sorted[1]
        prod = abs(a) * abs(b)
        if prod == 0:
            return 0
        return prod * (10**5)