class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        le=min([len(i) for i in strs])
        prefix=""
        for i in range(le):
            letter=strs[0][i]
            for word in strs :
                if word[i]!=letter:
                    return prefix
            prefix+=letter
        return prefix
                
