class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        ans = 0

        le = len(nums)
        
        dp = [[2]*2 for _ in range(le)]
        dp[-1][0] = dp[-1][1] = 1

        for i in range(le-3,-1,-1):
            diff1 = nums[i+1] - nums[i]
            diff2 = nums[i+2] - nums[i+1]
            if diff1 == diff2:
                dp[i][0] = 1+dp[i+1][0]
                dp[i][1] = 1+dp[i+1][1]
            else:
                # 1) nums[i], nums[i+1], nums[i+2] 중 하나만 바꿔도 길이 3은 항상 가능
                dp[i][1] = 3

                # 2) nums[i+1]을 바꿔서 nums[i]와 nums[i+2] 이후를 잇는 경우
                if (nums[i + 2] - nums[i]) % 2 == 0:
                    diff = (nums[i + 2] - nums[i]) // 2
                    if i + 3 < le and nums[i + 3] - nums[i + 2] == diff:
                        dp[i][1] = max(dp[i][1], 2 + dp[i + 2][0])

                # 3) nums[i+2]를 바꿔서 (nums[i], nums[i+1])의 공차 diff1으로 i+3 이후를 잇는 경우
                if i + 3 < le and nums[i + 3] - nums[i + 1] == 2 * diff1:
                    if i + 4 < le and nums[i + 4] - nums[i + 3] == diff1:
                        dp[i][1] = max(dp[i][1], 3 + dp[i + 3][0])
                    else:
                        dp[i][1] = max(dp[i][1], 4)

        # print(dp)

        ans = 1+dp[1][0]

        for i in range(len(nums)):
            ans = max(ans,dp[i][0]+(1 if i>0 else 0),dp[i][1])

        return ans