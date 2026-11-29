class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        ans = [False for _ in range(len(requests))]
        
        pars = [i for i in range(n)]

        def find(i):
            tl = []
            while pars[i] != i:
                tl.append(i)
                i = pars[i]
            for j in tl:
                pars[j] = i
            return i

        def union(i,j):
            pi,pj = find(i),find(j)
            pars[pj] = pi
        
        dis = defaultdict(set)

        for i,j in restrictions:
            dis[i].add(j)
            dis[j].add(i)

        def update_dis(i):
            nsd = set()
            for j in dis[i]:
                nsd.add(find(j))
            dis[i] = nsd

        for idx,(i,j) in enumerate(requests):
            pi,pj = find(i),find(j)
            update_dis(pi)
            update_dis(pj)
            if pj in dis[pi]:
                continue
            union(i,j)
            dis[pi] |= dis[pj]
            ans[idx] = True
            

        return ans