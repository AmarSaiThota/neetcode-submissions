class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        array = [1] * n
        
        # 1. Multiply prefix (everything to the left of i)
        prefix = 1
        for i in range(n):
            array[i] = prefix
            prefix *= nums[i]
            
        # 2. Multiply suffix (everything to the right of i)
        suffix = 1
        for i in range(n - 1, -1, -1):
            array[i] *= suffix
            suffix *= nums[i]
            
        return array
