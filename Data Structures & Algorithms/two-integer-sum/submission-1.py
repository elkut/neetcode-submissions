class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = {}
        
        for i,n in enumerate(nums):
            j = target - n
            if j in result:
                return [result[j],i]
            
            result[n] = i
            

            
        return [0,0]