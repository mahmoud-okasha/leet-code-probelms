class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        i=0
        j=len(height)-1
        max=0
        while i!=j:
            new=(j-i)*min(height[i],height[j])
            if new>max:
                max=new
            elif height[i]>height[j]:
                j-=1
            else:
                i+=1
        return max
        
            
            
