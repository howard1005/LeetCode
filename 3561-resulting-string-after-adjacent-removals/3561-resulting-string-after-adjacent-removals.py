class Solution:
    def resultingString(self, s: str) -> str:
        ans = ''

        st = []
        for c in s:
            if st:
                diff = abs(ord(st[-1])-ord(c))
                if diff in (1,25):
                    st.pop()
                    continue
            st.append(c)

        ans = ''.join(st)

        return ans