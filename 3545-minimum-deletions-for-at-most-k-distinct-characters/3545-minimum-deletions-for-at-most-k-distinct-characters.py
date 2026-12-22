from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        ans = 0

        l = Counter(s).most_common()
        while len(l) > k:
            ans += l.pop()[1]
            
        return ans