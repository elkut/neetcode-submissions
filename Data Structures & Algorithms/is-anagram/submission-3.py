class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False

        count = [0] * 26

        for i in range(len(s)):
            count[ord('a') - ord(s[i])] += 1
            count[ord('a') - ord(t[i])] -= 1
        
        return all(c == 0 for c in count)

       
       