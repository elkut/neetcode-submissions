class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)  # [2,20,10,3,4,5]
        longest = 0

        # [2,20,4,10,3,4,5]

        for n in numSet:
            count = 0
            # [0] = n = 2
            if n - 1 not in numSet:
                count += 1
                while n + 1 in numSet:
                    count += 1
                    n += 1

            longest = max(count, longest)

        return longest
