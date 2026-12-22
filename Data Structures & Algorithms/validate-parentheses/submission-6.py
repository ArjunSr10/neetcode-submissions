class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for i in range(len(s)):
            if s[i] in "([{":
                stack.append(s[i])
            elif not stack:
                return False
            elif s[i] == ")":
                if stack[-1] != "(":
                    return False
                stack.pop()
            elif s[i] == "]":
                if stack[-1] != "[":
                    return False
                stack.pop()
            elif s[i] == "}":
                if stack[-1] != "{":
                    return False
                stack.pop()

        return not stack