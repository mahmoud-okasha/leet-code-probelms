class Solution:
    def reverse(self, x: int) -> int:
        sign=1
        if x<0 :
            sign=-1
            x=x *sign
        x=int(str(x)[::-1])
        if x> 2**31:
            return 0
        if sign==-1:
            return x*sign
        return x

        
