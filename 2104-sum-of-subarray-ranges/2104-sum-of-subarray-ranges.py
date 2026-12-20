class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0
        le = len(nums)
        for i in range(le):
            mn,mx = inf,-inf
            for j in range(i,le):
                n = nums[j]
                mn,mx = min(mn,n),max(mx,n)
                ans += mx-mn
        return ans