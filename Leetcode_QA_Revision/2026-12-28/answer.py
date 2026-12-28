class Solution:
def minLights(self, lights: list[int]) -> int:
n = len(lights)
diff = [0] * (n + 1)
for i, v in enumerate(lights):
if v > 0:
left = max(0, i - v)
right = min(n - 1, i + v)
diff[left] += 1
diff[right + 1] -= 1