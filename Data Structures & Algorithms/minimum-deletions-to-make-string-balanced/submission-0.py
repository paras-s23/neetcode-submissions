class Solution:
    def minimumDeletions(self, s: str) -> int:
        deletions = bs = 0
        for c in s:
            if c == 'b':
                bs += 1
            else:
                deletions = min(deletions + 1, bs)
        return deletions
