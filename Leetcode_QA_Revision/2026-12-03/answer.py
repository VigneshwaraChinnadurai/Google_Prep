class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        from collections import deque

        grp = group[:]
        g = m
        for i in range(n):
            if grp[i] == -1:
                grp[i] = g
                g += 1

        def topo(nodes, adj, indeg):
            q = deque(v for v in nodes if indeg[v] == 0)
            out = []
            while q:
                u = q.popleft()
                out.append(u)
                for w in adj[u]:
                    indeg[w] -= 1
                    if indeg[w] == 0:
                        q.append(w)
            return out if len(out) == len(nodes) else None

        item_adj = [[] for _ in range(n)]
        item_in = [0] * n
        grp_adj = [[] for _ in range(g)]
        grp_in = [0] * g
        for i in range(n):
            for b in beforeItems[i]:
                item_adj[b].append(i)
                item_in[i] += 1
                if grp[b] != grp[i]:
                    grp_adj[grp[b]].append(grp[i])
                    grp_in[grp[i]] += 1

        item_order = topo(list(range(n)), item_adj, item_in)
        if item_order is None:
            return []
        grp_order = topo(list(range(g)), grp_adj, grp_in)
        if grp_order is None:
            return []

        members = [[] for _ in range(g)]
        for v in item_order:
            members[grp[v]].append(v)

        res = []
        for gid in grp_order:
            res.extend(members[gid])
        return res