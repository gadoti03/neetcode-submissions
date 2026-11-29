class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # 1 2 3 4 5 -> left < right (compreso cerco in mezzo)
        # 3 4 5 0 1 2 -> left > right (> left < right in mezzo)

        left = 0
        right = len(nums)-1
        mid = (left+right)//2

        while left<=right:
            print(left, right, mid)
            if nums[left] <= nums[right]:
                if nums[mid] == target:
                    return mid
                elif nums[mid] <= target:
                    left = mid + 1
                else:
                    right = mid - 1
            else:
                if nums[mid] == target:
                    return mid
                elif nums[left] <= nums[mid]:
                    if nums[left]<=target<=nums[mid]:
                        right = mid -1
                    else:
                        left = mid + 1
                else:
                    if nums[mid] <= target <= nums[right]:
                        left = mid + 1
                    else:
                        right = mid - 1
            mid = (left+right)//2
            print(left, right, mid)
        return -1

