class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        if len(nums)<=2:
            return len(nums)

        ans = 0
        
        dp = [[1]*2 for _ in range(len(nums))]

        for i in range(len(nums)-2,-1,-1):
            if nums[i] <= nums[i+1]:
                dp[i][0] = 1+dp[i+1][0]
                dp[i][1] = 1+dp[i+1][1]
                # 추가: nums[i+1] 자체를 수정해서 nums[i]와 nums[i+2]를 연결하는 경우
                if i + 2 < len(nums) and nums[i] <= nums[i + 2]:
                    dp[i][1] = max(dp[i][1], 2 + dp[i + 2][0])
            elif i+2<len(nums) and nums[i] <= nums[i+2]:
                dp[i][1] = 2+dp[i+2][0]
            else:
                dp[i][1] = 2

        # print(dp)

        ans = 1+dp[1][0]

        for i in range(len(nums)):
            ans = max(ans,dp[i][0]+(1 if i>0 else 0),dp[i][1])

        return ans