class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = []

        for s in strs:
            count = len(s)
            encode.append(str(count))
            encode.append("#")
            encode.append(s)
        
        return "".join(encode)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            j = i
            # 0123456789
            # 5#Hello5#World
            while s[j] != "#":
                j +=1
            length = int(s[i:j]) # 0 - 1
            result.append(s[j+1 : j+1+length])
            i = j+1+length

        return result
            

            