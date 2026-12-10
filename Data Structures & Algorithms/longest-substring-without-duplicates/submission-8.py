class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len=1
        temp=1
        if len(s)==0:
            return 0
        elif len(s)==1:
            return 1
        elif len(s)==2:
            if ord(s[1])-ord(s[0])>0:
                return 2 
            else:
                return 1
        for index in range(0,(len(s)-1)):
                if ord(s[index+1])-ord(s[index])>=0:
                    temp+=1
                else:
                    max_len=max(temp,max_len)
                    temp=1
        return max_len
                    





        