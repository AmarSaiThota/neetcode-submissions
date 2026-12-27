class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}

        for i in range(len(strs)):
            sorted_str = "".join(sorted(strs[i]))

            if sorted_str not in hashmap:
                hashmap[sorted_str] = []
                
            
            hashmap[sorted_str].append(strs[i])

        return list(hashmap.values())

        