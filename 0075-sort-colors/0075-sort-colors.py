class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        count=[0]*3
        for i in nums:
            count[i]+=1
        nums[:]=[]
        for i in range(len(count)):
            for j in range(count[i]):
                nums.append(i)
        


        