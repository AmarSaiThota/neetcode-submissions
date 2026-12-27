class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        for n in nums:
            if n not in hashmap:
                hashmap[n] = 1
            else:
                hashmap[n] += 1

        pairs = sorted(hashmap.items(), key=lambda item: item[1], reverse=True)
        return [num for num, count in pairs[:k]]



                    
                    
                


            

        
        
        
        