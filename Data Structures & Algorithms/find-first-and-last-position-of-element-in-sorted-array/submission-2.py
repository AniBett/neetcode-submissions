class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left = 0
        right = len(nums) - 1
        idx = [-1,-1]
        while left <= right:
            middle = (left+right) // 2
            if nums[middle] < target:
                left = middle+1
            elif nums[middle] > target:
                right = middle-1
            elif nums[middle] == target:
                idx[0] = middle
                right = middle - 1
        left = 0
        right = len(nums) - 1
        while left<= right:
            middle = (left+right) // 2
            if nums[middle] < target:
                left = middle+1
            elif nums[middle] > target:
                right = middle-1
            elif nums[middle] == target:
                idx[1] = middle
                left = middle + 1
        return idx



        