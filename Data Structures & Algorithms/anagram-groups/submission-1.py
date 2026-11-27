class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagram = {}

        for w in strs:
            s = "".join(sorted(w))

            if s in anagram:
                anagram[s].append(w)
            else:
                anagram[s] = [w]
        
        return list(anagram.values())