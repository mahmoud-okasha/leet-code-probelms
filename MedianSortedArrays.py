class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        merge=[]
        i,j=0,0
        while i<len(nums1) and j<len(nums2):
            if nums1[i]<nums2[j]:
                merge.append(nums1[i])
                i+=1
            else:
                merge.append(nums2[j])
                j+=1
        if i==len(nums1):
            merge.extend(nums2[j:])
        else:
            merge.extend(nums1[i:])
        if len(merge)%2==0:
            med=merge[len(merge)//2]+merge[len(merge)//2 -1]
            med*=0.5
        else:
            med=merge[len(merge)//2]
        return med
