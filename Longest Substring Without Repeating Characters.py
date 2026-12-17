class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        max=0
        for i in range(len(s)):
            m=1
            for j in range(i+1,len(s)):
                if s[j] not in s[i:j]:
                    m+=1
                
                if j==len(s)-1 or s[j] in s[i:j]:
                    if m>max:
                        max=m
                    break
        if len(s)==0 or len(s)==1:
            return len(s)
        
        return max
        
            
            
            
