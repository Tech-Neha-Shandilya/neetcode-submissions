class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result=set()
        for i in range(0,len(nums)):
            desire_nums=set()
            for j in range(i+1,len(nums)):
                temp=-(nums[i]+nums[j])#-[-1+0]=1
                if temp in desire_nums:
                    pair_set=[nums[i],nums[j],temp]
                    result.add(tuple(sorted(pair_set)))
                desire_nums.add(nums[j])
        return [list(num)for num in result]



                






            

        
        