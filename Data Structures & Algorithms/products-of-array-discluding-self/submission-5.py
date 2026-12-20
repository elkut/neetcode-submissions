class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)

        # 0 1 2 3
        #[1,2,4,6]

        prefix = 1
        for i in range(len(nums)):
          res[i] = prefix
          prefix *= nums[i] 

        suffix = 1
        for j in range(len(nums)-1, -1, -1):
            res[j] *= suffix
            suffix *= nums[j]
        
        return res



