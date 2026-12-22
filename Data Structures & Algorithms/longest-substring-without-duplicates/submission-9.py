class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        max_len=0
        temp_len=1
        for c in range(1,len(s)):
            if ord(s[l])+1!=ord(s[c]):
                temp_len=1
            else:
                temp_len+=1
            l+=1
            max_len=max(max_len,temp_len)
        return max_len
        

        