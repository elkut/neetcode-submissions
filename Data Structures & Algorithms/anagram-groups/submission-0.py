class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        hashmap = {} # string -> index

        # loop throuh the strs array, and add each s&i pair into hashmap
        # do a sort check, e.g acb => sort => abc (store sorted string in the map)
        # so that we can copmpare see if there's anagrams

        for i, s in enumerate(strs):
            sortedStr = "".join(sorted(s))

            # check if
            if sortedStr in hashmap:
               hashmap[sortedStr].append(s)
            else:
                # add to map => ["Sorted": ["s"]]
                hashmap[sortedStr] = [s]

        # here can we return the values only? 
        return list(hashmap.values())