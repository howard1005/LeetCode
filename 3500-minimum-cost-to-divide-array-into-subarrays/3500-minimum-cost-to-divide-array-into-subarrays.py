class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:

        le = len(nums)

        pref_n = nums[:]
        for i in range(1, le):
            pref_n[i] += pref_n[i - 1]

        cuml = cost[:]

        for i in range(le-2,-1,-1):
            cuml[i] += cuml[i+1]

        dp = [inf for _ in range(le)]
        dp[-1] = (pref_n[-1] + k) * cost[-1]

        for i in range(le - 2, -1, -1):
            cumc = 0
            for j in range(i, le):
                cumn = pref_n[j]  # i 루프마다 0으로 초기화하지 않음
                cumc += cost[j]
                dp[i] = min(
                    dp[i],
                    (cumn + k) * cumc
                    + (dp[j + 1] if j + 1 < le else 0)
                    + (k * cuml[j + 1] if j + 1 < le else 0),
                )

        return dp[0]
            
