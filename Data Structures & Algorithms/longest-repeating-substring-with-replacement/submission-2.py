class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        charSet = set(s)
        maxLength = 0

        for uniqueChar in charSet:
            l, r = 0, 0
            replacements = 0

            while r < len(s):
                if s[r] != uniqueChar:
                    replacements += 1

                while replacements > k:
                    if s[l] != uniqueChar:
                        replacements -= 1
                    l += 1

                maxLength = max(maxLength, r - l + 1)
                r += 1

        return maxLength