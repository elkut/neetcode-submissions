class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        arr = []
        for v in count:
            arr.append((count[v], v))
        
        arr.sort(reverse=True)

        res = []
        for j in range(k):
            res.append(arr[j][1])
        
        return res