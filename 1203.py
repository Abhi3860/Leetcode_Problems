from collections import defaultdict, deque
from typing import List

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_graph = defaultdict(list)
        group_graph = defaultdict(list)
        item_indeg = [0] * n
        group_indeg = [0] * m

        for i in range(n):
            for b in beforeItems[i]:
                item_graph[b].append(i)
                item_indeg[i] += 1
                if group[b] != group[i]:
                    group_graph[group[b]].append(group[i])
                    group_indeg[group[i]] += 1

        def topo(count, graph, indeg):
            q = deque(x for x in range(count) if indeg[x] == 0)
            res = []
            while q:
                x = q.popleft()
                res.append(x)
                for y in graph[x]:
                    indeg[y] -= 1
                    if indeg[y] == 0:
                        q.append(y)
            return res if len(res) == count else []

        items = topo(n, item_graph, item_indeg)
        groups = topo(m, group_graph, group_indeg)
        if not items or not groups:
            return []

        by_group = defaultdict(list)
        for i in items:
            by_group[group[i]].append(i)

        return [i for g in groups for i in by_group[g]]