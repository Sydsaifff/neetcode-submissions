class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        l , r = 0 , len(nums) - 1

        while l <= r:
            mid = (l + r) // 2
            if ((mid - 1 < 0 or nums[mid - 1] != nums[mid]) and ( mid + 1 == len(nums) or nums[mid] != nums[mid + 1])):
                return nums[mid]
            
            leftsize = mid - 1 if nums[mid - 1] == nums[mid] else mid

            if leftsize % 2 == 0:
                l = mid + 1
            else:
                r = mid - 1

        