class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        pre = [None]*len(s)
        sub = [None]*len(s)

        i,j = 0,0
        while i<len(s) and j<len(t):
            if s[i] == t[j]:
                pre[i] = j
                i += 1
            j += 1
        
        i,j = len(s)-1,len(t)-1
        while i>=0 and j>=0:
            if s[i] == t[j]:
                sub[i] = j
                i -= 1
            j -= 1

        # print(pre,sub)
        
        for i in range(len(s)):
            l = -1 if i == 0 else pre[i - 1]
            r = len(t) if i == len(s) - 1 else sub[i + 1]
            if l is not None and r is not None and l + 1 < r:
                return True

        return False