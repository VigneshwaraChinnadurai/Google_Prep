from typing import List

class Solution:
def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
prereq = [0] * n
for u, v in edges:
prereq[v] |= 1 << u