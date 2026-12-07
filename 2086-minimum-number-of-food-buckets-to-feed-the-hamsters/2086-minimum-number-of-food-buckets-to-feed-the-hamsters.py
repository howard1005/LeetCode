class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        ans = 0

        l = list(hamsters)
        
        for i,c in enumerate(l):
            if c != 'H':
                continue
            if i-1>=0:
                if l[i-1] == 'M':
                    continue
                if l[i-1] == 'H':
                    if i+1<len(l):
                        if l[i+1] == 'H':
                            return -1
                        elif l[i+1] == '.':
                            ans += 1
                            l[i+1] = 'M'
                    else:
                        return -1
                if l[i-1] == '.':
                    if i+1<len(l):
                        if l[i+1] == 'H':
                            ans += 1
                            l[i-1] = 'M'
                        elif l[i+1] == '.':
                            ans += 1
                            l[i+1] = 'M'
                    else:
                        ans += 1
                        l[i-1] = 'M'

            else:
                if i+1<len(l):
                    if l[i+1] == 'H':
                        return -1
                    elif l[i+1] == '.':
                        ans += 1
                        l[i+1] = 'M'
                else:
                    return -1

        # print(l)

        return ans