class Solution:
    def encode(self, strs: List[str]) -> str:
        encode = []
        for s in strs:
            count = len(s)
            encode.append(str(count))  # 9Hello
            encode.append("#")
            encode.append(s)  # 5#Hello5#World

        return "".join(encode)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1

            length = int(s[i:j])
            result.append(s[j + 1 : j + length + 1])
            i = j + length + 1
            
        return result
