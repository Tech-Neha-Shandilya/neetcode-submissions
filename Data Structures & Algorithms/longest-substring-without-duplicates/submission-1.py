class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        max_len=1
        temp=1
        for index in range(1,len(s)-1):
            if len(s)==0:
                return 0
            elif len(s)==1:
                return 1
            elif len(s)==2:
                if ord(s[index+1])-ord(s[index])==1:
                    return 2 
                else:
                    return 1
            else:
                if ord(s[index])-ord(s[left])>0:
                    temp+=1
                else:
                    max_len=max(max_len,temp)
                    temp=1

        return max_len
                    





        