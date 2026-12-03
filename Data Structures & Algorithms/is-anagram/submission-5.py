class Solution:
    from collections import defaultdict
    def isAnagram(self, s: str, t: str) -> bool:
        # result=True
        # check=set(s)
        # if len(s)!=len(t):
        #     result=False
        #     return result
        # for m1 in check:
        #     #result1[m1]=result1.get(0,m1)+1
        #     if s.count(m1)==t.count(m1):
        #         continue
        #     else:
        #         result=False
        #         break
        # return result
        R1=defaultdict(int)
        R2=defaultdict(int)
        for i in s:
            R1[i]+=1
        for i in t:
            R2[i]+=1
        if R1==R2:
            return True
        else:
            return False
        




        