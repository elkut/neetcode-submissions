class Solution:
    def encode(self, strs: List[str]) -> str:
        encode = []

        for word in strs:
            count = str(len(word))
            encode.append(count)
            encode.append("#")
            encode.append(word)

        return "".join(encode)

    def decode(self, s: str) -> List[str]:
        decode = []
        i = 0

        # 5#Hello5#World
        while i < len(s):
            j = i
            length = 0

            while s[j] != "#":
                j += 1

            length = int(s[i:j])
            decode.append(s[j + 1 : j + length + 1])
            i = j + length + 1

        return decode
