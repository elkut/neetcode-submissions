class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = {} # numer -> index

        for i, num in enumerate(nums):
            diff = target - num

            if diff in result:
                return [result[diff], i]
            
            result[num] = i

        return []