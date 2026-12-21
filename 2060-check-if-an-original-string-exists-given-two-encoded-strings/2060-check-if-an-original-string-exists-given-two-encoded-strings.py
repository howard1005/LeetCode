from functools import lru_cache


class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        def splits(num: int) -> set[int]:
            # 연속된 숫자 전체 값과 가능한 모든 분할 합을 반환
            s = str(num)
            m = len(s)
            res = {num}
            for mask in range(1, 1 << (m - 1)):
                total = 0
                cur = int(s[0])
                for idx in range(m - 1):
                    if mask & (1 << idx):
                        total += cur
                        cur = int(s[idx + 1])
                    else:
                        cur = cur * 10 + int(s[idx + 1])
                total += cur
                res.add(total)
            return res

        def read_num(s: str, idx: int) -> tuple[int, int]:
            val = 0
            n = len(s)
            while idx < n and s[idx].isdigit():
                val = val * 10 + int(s[idx])
                idx += 1
            return val, idx

        @lru_cache(None)
        def dfs(i: int, j: int, diff: int) -> bool:
            # 1. 두 문자열을 모두 끝까지 읽었을 때
            if i == len(s1) and j == len(s2):
                return diff == 0

            # 2. s1에 숫자가 있으면 분할 길이만큼 앞서 나감
            if i < len(s1) and s1[i].isdigit():
                num, ni = read_num(s1, i)
                for v in splits(num):
                    if dfs(ni, j, diff + v):
                        return True
                return False

            # 3. s2에 숫자가 있으면 분할 길이만큼 반대 방향으로 진행
            if j < len(s2) and s2[j].isdigit():
                num, nj = read_num(s2, j)
                for v in splits(num):
                    if dfs(i, nj, diff - v):
                        return True
                return False

            # 4. 이제 s1[i], s2[j] 모두 문자이거나 한쪽이 끝난 상태
            # s1 쪽에 매칭할 * 길이가 남아 있는 경우 -> s2의 일반 문자 1개를 소비
            if diff > 0:
                if j < len(s2):
                    return dfs(i, j + 1, diff - 1)
                return False

            # s2 쪽에 매칭할 * 길이가 남아 있는 경우 -> s1의 일반 문자 1개를 소비
            if diff < 0:
                if i < len(s1):
                    return dfs(i + 1, j, diff + 1)
                return False

            # diff == 0: 두 문자열의 현재 문자가 정확히 같아야 매칭 가능
            if i < len(s1) and j < len(s2) and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)