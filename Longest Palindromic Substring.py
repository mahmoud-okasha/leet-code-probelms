class Solution:
    def longestPalindrome(self, s: str) -> str:
        if len(s)==1:
            return s
        long_p=""
        length=0
        for i in range(len(s)):
            for j in range (i ,len(s)):
                t=s[i:j+1]
                if t==t[::-1] :
                    if len(t)> length:
                        long_p=t
                        length=len(t)
        return long_p
