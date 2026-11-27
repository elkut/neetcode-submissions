class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequent = {} # num, frequency

        for n in nums:
            ##if n in frequent:
                frequent[n] = frequent.get(n, 0) + 1
            ##else:
                ##frequent[n] = 
            
        # Sort the hashmap by value
        s_by_val = dict(sorted(frequent.items(), key=lambda item: item[1], reverse=True))    
        
        # Return k most frequent elements, the top k frequent 
        return list(s_by_val)[:k]