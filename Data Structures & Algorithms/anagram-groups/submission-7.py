class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        hashmap = {}
        
        for char in strs:
            char_sorted = "".join(sorted(char))
            if char_sorted not in hashmap:
                hashmap[char_sorted] = []
            hashmap[char_sorted].append(char)

        return list(hashmap.values())
            

        

        