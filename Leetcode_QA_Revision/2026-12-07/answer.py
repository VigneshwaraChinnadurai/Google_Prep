class Solution:
def minimumBuckets(self, hamsters: str) -> int:
n = len(hamsters)
h = list(hamsters)
ans = 0
for i in range(n):
if h[i] == 'H':
# Check if already fed by a bucket on its left
if i > 0 and h[i - 1] == 'B':
continue
# Try placing a bucket on its right first (optimal to serve both right and future hamsters if possible)
if i + 1 < n and h[i + 1] == '.':
h[i + 1] = 'B'
ans += 1
# Otherwise, try placing a bucket on its left
elif i > 0 and h[i - 1] == '.':
h[i - 1] = 'B'
ans += 1
else:
return -1
return ans