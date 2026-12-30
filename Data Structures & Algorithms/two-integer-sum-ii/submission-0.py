class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l=0
        r=len(nums)-1
        res=List[int]
        while l<r:
            sums=nums[l]+nums[r]
            if sums == target:
                return [nums[l],nums[r]]
            elif sums>target:
                r-=1
            elif sums<target:
                l+=1
        return res



        