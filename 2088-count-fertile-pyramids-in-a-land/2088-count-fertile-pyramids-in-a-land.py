class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        ans = 0

        m,n = len(grid),len(grid[0])

        bd = [[-1 for _ in range(n)] for _ in range(m)]

        for i in range(m):
            cum = 0
            for j in range(n):
                if grid[i][j]:
                    cum += 1
                    bd[i][j] = cum
                else:
                    cum = 0
                # print(i,j,bd[i][j],cnt)

        for i in range(m):
            cum = 0
            for j in range(n-1,-1,-1):
                if grid[i][j]:
                    cum += 1
                    bd[i][j] = min(bd[i][j],cum)-1
                else:
                    cum = 0

        # 3. 정방향 피라미드 (위 -> 아래)
        for j in range(n):
            cum = 0
            for i in range(m):
                if bd[i][j] >= 0:
                    cum = min(cum + 1, bd[i][j] + 1)
                else:
                    cum = 0
                if cum >= 2:
                    ans += cum - 1

        # 4. 역방향 피라미드 (아래 -> 위)
        for j in range(n):
            cum = 0
            for i in range(m - 1, -1, -1):
                if bd[i][j] >= 0:
                    cum = min(cum + 1, bd[i][j] + 1)
                else:
                    cum = 0
                if cum >= 2:
                    ans += cum - 1

                
        
        return ans
                
                