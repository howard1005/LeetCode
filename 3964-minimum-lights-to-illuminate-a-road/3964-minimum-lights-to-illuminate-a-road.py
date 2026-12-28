class Solution:
    def minLights(self, lights: list[int]) -> int:
        ans = 0

        n = len(lights)

        l = [0 for _ in range(n+4)]
        for i,v in enumerate(lights):
            if v == 0:
                continue
            l[max(0, i - v)] += 1 
            l[min(n, i + v + 1)] -= 1 
        for i in range(1,n+1):
            l[i] += l[i-1]

        # print(l)

        for i in range(n):
            if l[i] == 0:
                l[i] = 1
                l[i+1] = 1
                l[i+2] = 1
                ans += 1

        return ans
            