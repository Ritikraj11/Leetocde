
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        low = 0
        high = n - 1
        lb = -1
        ub = -1

        # Find first occurrence
        while low <= high:
            mid = low + (high - low) // 2

            if target <= nums[mid]:
                if target == nums[mid]:
                    lb = mid
                high = mid - 1
            else:
                low = mid + 1

        # Reset pointers
        low = 0
        high = n - 1

        # Find last occurrence
        while low <= high:
            mid = low + (high - low) // 2

            if target >= nums[mid]:
                if target == nums[mid]:
                    ub = mid
                low = mid + 1
            else:
                high = mid - 1

        return [lb, ub]
