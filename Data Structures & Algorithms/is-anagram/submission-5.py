class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        
        anagram = [0] * 26

        for i in range(len(s)):
            #racecar
            anagram[(ord('a') - ord(s[i]))] += 1
            #carrace
            anagram[(ord('a') - ord(t[i]))] -= 1
        

        return all(i == 0 for i in anagram )