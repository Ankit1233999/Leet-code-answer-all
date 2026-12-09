
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:

        # Store allowed character replacements
        graph = {}

        for old, new in mappings:
            if old not in graph:
                graph[old] = set()
            graph[old].add(new)

        # Check every possible substring
        for i in range(len(s) - len(sub) + 1):

            match = True

            for j in range(len(sub)):

                if s[i + j] == sub[j]:
                    continue

                if s[i + j] not in graph.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
