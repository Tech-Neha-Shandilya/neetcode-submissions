class Solution:
    from collections import defaultdict

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result_map=defaultdict(list)
        for word in strs:
            result_map["".join(sorted(word))].append(word)
        return(list(result_map.values()))





        

                


       