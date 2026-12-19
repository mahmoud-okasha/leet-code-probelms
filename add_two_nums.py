# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
         def calcSum(l):
             sum=0
             i=1
             while l!=None:
                 sum +=l.val*i
                 i*=10
                 l=l.next
             return sum
         all=calcSum(l1)+calcSum(l2)
         

         l3=ListNode(all%10,)
         if all >9:
             new=ListNode()
             l3.next=new
             st=str(all)[::-1][1:]
             for i in range(len(st)) :
                 new.val=int(st[i])
                 if i!= len(st)- 1:
                     new.next=ListNode()
                     new=new.next
         return l3


            




