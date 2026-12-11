class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        suffix = [0] * (n)
        suffix[n-1] = -1

        for i in range(n-2, -1, -1):
            if arr[i + 1] > suffix[i+1]:
                suffix[i] = arr[i+1] 
            else:
                suffix[i] = suffix[i+1]
        
        return suffix