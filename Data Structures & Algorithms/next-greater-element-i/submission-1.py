class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        stack = []
        next_greater = {}
        result = []

        for num in nums2:
            while stack and stack[-1] < num:
                val = stack.pop()
                next_greater[val] = num
            stack.append(num)
        # Pop smaller elements and record
        # their next greater value

        # Push the current number
        for num in nums1:
            if num in next_greater:
                result.append(next_greater[num])
            else:
                result.append(-1)
        return result



    # Build the result for nums1,
    
    # using -1 when no greater value exists

        