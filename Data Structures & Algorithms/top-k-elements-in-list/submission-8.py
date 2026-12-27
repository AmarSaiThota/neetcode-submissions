class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counter = Counter(nums)

        top_k_elements = [item for item, count in counter.most_common(k)]

        return top_k_elements


        