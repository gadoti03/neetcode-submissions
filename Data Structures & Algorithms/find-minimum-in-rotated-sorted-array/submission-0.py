
class Solution:
    def findMin(self, nums: List[int]) -> int:
        # 3 cases
        # [1 2 3 4 5] - + -> left
        # [4 5 1 2 3] + + -> left
        # [3 4 5 1 2] - - -> right

        left = 0
        right = len(nums)-1
        mid = (left+right)//2

        min_value = nums[0]

        while left<=right and left>=0:
            min_value = min(min_value, nums[mid])
            if nums[left]<=nums[mid]<=nums[right]:
                right -=1
            elif nums[left] >= nums[mid] and nums[right] >= nums[mid]:
                right -=1
            else:
                left += 1
            
            mid = (left+right)//2
        
        return min_value