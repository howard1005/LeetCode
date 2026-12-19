class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        p = ''
        for w in words:
            p += w
            if s == p:
                return True
        return False