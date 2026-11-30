class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left = 0
        right = len(nums) - 1
        min_idx = float('inf')
        max_idx = float('-inf')
        idx = [-1,-1]
        while left <= right:
            middle = (left+right) // 2
            if nums[middle] < target:
                left = middle+1
            elif nums[middle] > target:
                right = right-1
            elif nums[middle] == target:
                idx[0] = min(middle, min_idx)
                right = middle - 1
        left = 0
        right = len(nums) - 1
        while left<= right:
            middle = (left+right) // 2
            if nums[middle] < target:
                left = middle+1
            elif nums[middle] > target:
                right = right-1
            elif nums[middle] == target:
                idx[1] = max(middle, max_idx)
                left = middle + 1
        return idx



        