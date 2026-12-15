class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        s=bisect.bisect_left(nums,target)
        l=bisect.bisect_right(nums,target)-1
        return [s,l] if s<=l and s<len(nums) and nums[s]==target else [-1,-1]
        