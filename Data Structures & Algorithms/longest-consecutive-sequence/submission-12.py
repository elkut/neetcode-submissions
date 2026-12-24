class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        uniq = set(nums)

        # see if num[i] - 1 exist
        # if yes, we need -1 till we find the starting point
        # starting point + 1 and check if it exist in the set
        # if yes
        # add them to list
        # if not find the next starting point
        # we also need to keep track of count

        longest = 0
        for n in uniq:
            count = 0
            if n - 1 not in uniq:
                while n + count in uniq:
                    count += 1

                longest = max(count, longest)

        return longest
