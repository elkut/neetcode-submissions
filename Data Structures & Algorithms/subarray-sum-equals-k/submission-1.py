class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = [0] * (len(nums) + 1)
        count = 0
        seen = {0:1}


        for i, n in enumerate(nums):
            prefix[i + 1] = prefix[i] + n
            current = prefix[i+1]

            count += seen.get(current - k, 0)
            seen[current] = 1 + seen.get(current, 0)

        return count