class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: List[List[int]]) -> str:
        pars = [i for i in range(len(s))]      
        
        def update(a):
            tl = []
            while a != pars[a]:
                tl.append(a)
                a = pars[a]
            for i in tl:
                pars[i] = a
            return a
        
        for pair in pairs:
            a,b = pair
            a = update(a)
            b = update(b)
            pars[b] = a
        ansl = ['' for _ in range(len(s))]
        
        ll = [[] for _ in range(len(s))]
        for i in range(len(s)):
            p = i
            p = update(p)
            ll[p].append(i)
        
        for l in ll:
            if l:
                l.sort()
                tl = sorted(list(map(lambda x:s[x],l)))
                for i in range(len(l)):
                    ansl[l[i]] = tl[i]
        
        return ''.join(ansl)