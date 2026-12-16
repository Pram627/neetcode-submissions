class Solution:

    def encode(self, strs: List[str]) -> str:
        result = ""

        for s in strs:
            result += str(len(s)) + "#" + s

        return result

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = i

            # Find the delimiter separating length and string
            while s[j] != "#":
                j += 1

            # Extract the length
            length = int(s[i:j])

            # Extract exactly that many characters
            word = s[j + 1 : j + 1 + length]
            result.append(word)

            # Move to the beginning of the next encoded string
            i = j + 1 + length

        return result