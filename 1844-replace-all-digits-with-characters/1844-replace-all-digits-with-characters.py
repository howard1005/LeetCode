class Solution:
    def replaceDigits(self, s: str) -> str:
        ans = ''
        
        for i,c in enumerate(s):
            if i&1:
                ans += chr(ord(ans[-1])+int(c))
            else:
                ans += c

        return ans
            