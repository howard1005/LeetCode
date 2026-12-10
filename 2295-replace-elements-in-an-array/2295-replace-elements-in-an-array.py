class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        ans = nums[:]

        d = {}
        for i,n in enumerate(nums):
            d[n] = i
        
        for a,b in operations:
            i = d[a]
            d[b] = i
            del d[a]
        for k,v in d.items():
            ans[v] = k

        return ans