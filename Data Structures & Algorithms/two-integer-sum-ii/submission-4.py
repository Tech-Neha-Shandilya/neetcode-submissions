class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l=0
        r=len(nums)-1
        res=[]
        while l<r:
            sums=nums[l]+nums[r]
            if sums == target:
                return [l+1,r+1]
            elif sums>target:
                r-=1
            else:
                l+=1
        return res



        