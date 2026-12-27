class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0

        l, r = 0, 1
        slidingWindow = set(s[l])
        maxLength = 1

        while r < len(s):
            if s[r] in slidingWindow:
                maxLength = max(maxLength, len(s[l:r]))
                while s[r] in slidingWindow:
                    slidingWindow.remove(s[l])
                    l += 1

                slidingWindow.add(s[r])

            else:
                slidingWindow.add(s[r])

            r += 1

        maxLength = max(maxLength, len(s[l:r]))
        return maxLength