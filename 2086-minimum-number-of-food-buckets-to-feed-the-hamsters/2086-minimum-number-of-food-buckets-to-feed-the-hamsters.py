
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0

        for i in range(n):
            if hamsters[i] == 'H':

                # Already fed by left bucket
                if i > 0 and hamsters[i - 1] == 'B':
                    continue

                # Place bucket on right if possible
                if i + 1 < n and hamsters[i + 1] == '.':
                    hamsters = hamsters[:i+1] + 'B' + hamsters[i+2:]
                    buckets += 1

                # Otherwise place bucket on left
                elif i > 0 and hamsters[i - 1] == '.':
                    hamsters = hamsters[:i-1] + 'B' + hamsters[i:]
                    buckets += 1

                # Impossible to feed
                else:
                    return -1

        return buckets
