class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:

        count = len(nums)
        ans = [0] * (count * 2)
        i = 0
        for n in nums:
            ans[i] = n
            ans[i + count] = n
            i += 1

        return ans
