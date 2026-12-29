class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        # 각 노드 i의 선행 노드(부모)들을 비트마스크로 저장
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        full_mask = (1 << n) - 1

        @cache
        def dfs(mask: int) -> int:
            # 모든 노드를 다 방문한 경우 종료
            if mask == full_mask:
                return 0

            pos = mask.bit_count() + 1
            ret = 0

            for i in range(n):
                # i번 노드를 아직 방문하지 않았고, 모든 선행 노드를 방문했다면
                val = 0
                if not (mask & (1 << i)) and (mask & pre[i]) == pre[i]:
                    val = score[i] * pos + dfs(mask | (1 << i))
                if val > ret:
                    ret = val

            return ret

        return dfs(0)