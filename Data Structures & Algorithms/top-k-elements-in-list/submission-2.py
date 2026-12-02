class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {} #num, count
        
        # 0 1 2 3 4 5
        # frequency bucket 
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n,0)

        for n, c in count.items():
            freq[c].append(n) # [1 : [1,2], 2 : [3]]
        
        # Needs to return the k most frequent
        # So we need to reverse the freq hash
        result = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                result.append(num)
                if len(result) == k:
                    return result

        
        return []