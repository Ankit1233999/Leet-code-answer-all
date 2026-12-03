
from typing import List
from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:

        # Step 1: Give every ungrouped item a unique group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Step 2: Create two graphs
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        groupItems = [[] for _ in range(m)]

        for i in range(n):
            groupItems[group[i]].append(i)

        # Step 3: Build graphs using dependencies
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Step 4: Topological sort function
        def topoSort(graph, indegree, nodes):

            q = deque()

            for node in nodes:
                if indegree[node] == 0:
                    q.append(node)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return result if len(result) == len(nodes) else []

        # Step 5: Sort groups
        sortedGroups = topoSort(
            groupGraph,
            groupIndegree,
            list(range(m))
        )

        if not sortedGroups:
            return []

        # Step 6: Sort items inside each group
        answer = []

        for g in sortedGroups:

            if not groupItems[g]:
                continue

            sortedItems = topoSort(
                itemGraph,
                itemIndegree,
                groupItems[g]
            )

            if not sortedItems:
                return []

            answer.extend(sortedItems)

        return answer
