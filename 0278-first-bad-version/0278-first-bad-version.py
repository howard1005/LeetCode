# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        ans = 0
        lo,hi = 1,n
        while lo<=hi:
            mi = (lo+hi)//2
            if isBadVersion(mi):
                ans = mi
                hi = mi-1
            else:
                lo = mi+1
        return ans