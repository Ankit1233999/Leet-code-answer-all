
class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:

        parent = list(range(len(s)))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            if rootA != rootB:
                parent[rootA] = rootB

        # Step 1: Connect indices
        for a, b in pairs:
            union(a, b)

        # Step 2: Group characters by connected component
        groups = {}

        for i in range(len(s)):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(s[i])

        # Step 3: Sort characters in each group
        for root in groups:
            groups[root].sort(reverse=True)

        # Step 4: Build the smallest string
        result = []

        for i in range(len(s)):
            root = find(i)
            result.append(groups[root].pop())

        return "".join(result)
