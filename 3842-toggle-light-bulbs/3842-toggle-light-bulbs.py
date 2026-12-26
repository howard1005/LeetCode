class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        sd = set()

        for b in bulbs:
            if b in sd:
                sd.remove(b)
            else:
                sd.add(b)
        
        ans = list(sd)
        ans.sort()

        return ans