class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)

        top_k_elements = []

        for item,count in counter.most_common(k):
            top_k_elements.append(item)
            


        return top_k_elements


        