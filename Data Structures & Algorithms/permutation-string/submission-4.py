class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1HashMap = {}

        for c in s1:
            s1HashMap[c] = s1HashMap.get(c, 0) + 1

        l, r = 0, 0
        s2HashMap = {}

        while r < len(s2):
            s2HashMap[s2[r]] = s2HashMap.get(s2[r], 0) + 1

            while r - l + 1 > len(s1):
                s2HashMap[s2[l]] -= 1

                if s2HashMap[s2[l]] == 0:
                    del s2HashMap[s2[l]]

                l += 1

            if s1HashMap == s2HashMap:
                return True

            r += 1

        return False