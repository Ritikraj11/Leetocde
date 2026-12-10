class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        n = len(nums)
        low = 0
        high = n - 1
        lb = n
    # Uses lower bound concept implemented with binary search
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] >= target:
                lb = mid
                high = mid - 1
            else:
                low = mid + 1
        return lb