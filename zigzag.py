class Solution(object):
    def convert(self, s, numRows):
        l=['' for _ in range(numRows)]
        dir=1
        start=0
        if numRows==1:
            return s
        for i in s:
            l[start]+=i
            
            if start==numRows-1 :
                dir=-1
            if  start==0:
                dir=1
            start+=dir
            
        return "".join(l)

        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
