class Solution:
def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
from collections import defaultdict
graph = defaultdict(list)
in_degree = defaultdict(int)
out_degree = defaultdict(int)
for u, v in pairs:
graph[u].append(v)
out_degree[u] += 1
in_degree[v] += 1
start_node = pairs[0][0]
for node in out_degree:
if out_degree[node] - in_degree[node] == 1:
start_node = node
break
stack = [start_node]
res = []
while stack:
while graph[stack[-1]]:
next_node = graph[stack[-1]].pop()
stack.append(next_node)
res.append(stack.pop())
res.reverse()
return [[res[i], res[i+1]] for i in range(len(res) - 1)]