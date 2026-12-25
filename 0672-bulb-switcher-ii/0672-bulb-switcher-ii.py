class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 6)
        states = set()

        for mask in range(16):
            cnt = mask.bit_count()

            if cnt > presses or (presses - cnt) % 2:
                continue

            bulbs = [1] * n

            for i in range(n):
                if mask & 1:
                    bulbs[i] ^= 1
                if mask & 2 and i % 2 == 1:
                    bulbs[i] ^= 1
                if mask & 4 and i % 2 == 0:
                    bulbs[i] ^= 1
                if mask & 8 and i % 3 == 0:
                    bulbs[i] ^= 1

            states.add(tuple(bulbs))

        return len(states)