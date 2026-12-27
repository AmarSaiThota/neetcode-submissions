class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0

        array = []

        sorted_nums = sorted(set(nums))

        array.append([sorted_nums[0]])

        for i in sorted_nums:
            if array[-1][-1] == i - 1:
                array[-1].append(i)
            else:
                array.append([i])

        return max(len(run) for run in array)


        


            


            
        