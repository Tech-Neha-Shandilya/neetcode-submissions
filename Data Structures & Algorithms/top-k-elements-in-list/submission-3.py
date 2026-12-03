class Solution:
    from collections import defaultdict
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map={}
        result=[]
        for num in nums:
            hash_map[num]=hash_map.get(num, 0) + 1
        sorted_pairs = sorted(hash_map.items(), key=lambda x: x[1], reverse=True)
        for count in range(0,k):
            result.append(sorted_pairs[count][0])
        return result
        ########################
        # result_map=defaultdict(int)
        # result_list=[]
        # for num in nums:
        #     result_map[num]+=1
        # result_map=dict(sorted(result_map.items(),key=lambda item:item[1],reverse=True))
        # count=1
        # for item in result_map.keys():
        #     if count<=2:
        #         result_list.append(item)
        #         count+=1
        #     else:
        #         break

        # return result_list




        


        