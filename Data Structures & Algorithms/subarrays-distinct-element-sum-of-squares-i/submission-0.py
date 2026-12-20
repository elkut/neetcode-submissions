class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        total = 0

        for i in range(len(nums)):
            distinct = set()

            for j in range(i, len(nums)):
                distinct.add(nums[j])
                total += len(distinct) ** 2
            
        return total
