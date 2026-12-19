class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        #freq = [[] for i in range(len(nums) + 1)]

        freq = []
        for i in range(len(nums) + 1):
            freq.append([])
 
        for n in nums:
            count[n] = 1 + count.get(n,0)
        
        for v in count:
            freq[count[v]].append(v)
        
        res = []
        for i in range(len(freq)-1, 0, -1):
            for j in freq[i]:
                res.append(j)
                if len(res) == k:
                    return res
        
        return res