class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        stack=[-1]
        d={}
        for i in nums2:
            while stack and stack[-1]<i:
                l=stack.pop()
                d[l] = i
            stack.append(i)
            
        
        arr=[-1]*len(nums1)
        for i in range(len(nums1)):
            if nums1[i] in d:
                arr[i] = d[nums1[i]]
        return arr

        