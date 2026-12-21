class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = ""

        for s in strs:
            encoded += str(len(s)) + "/"
            for c in s:
                encoded += str(ord(c)) + "."

        return encoded

    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0

        while i < len(s):
            j = i

            while s[j] != "/":
                j += 1

            string_length = int(s[i:j])
            i = j + 1
            curr_string = ""

            for _ in range(string_length):
                j = i

                while s[j] != ".":
                    j += 1

                ordinal_value = int(s[i:j])
                curr_string += chr(ordinal_value)
                i = j + 1

            decoded.append(curr_string)

        return decoded

