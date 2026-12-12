class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        ans = 0

        nums.sort(reverse=True,key=lambda x: abs(x))

        ans = abs(nums[0]*nums[1]*100000)

        return ans