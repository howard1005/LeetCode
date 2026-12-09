class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        d = defaultdict(set)
        for a,b in mappings:
            d[a].add(b)

        for i in range(len(s)-len(sub)+1):
            f = True
            for j in range(len(sub)):
                k = i+j
                a,b = sub[j],s[k]
                # print(a,b)
                if a != b:
                    if b in d[a]:
                        pass
                    else:
                        f = False
                        break
            if f:
                return True
        
        return False
