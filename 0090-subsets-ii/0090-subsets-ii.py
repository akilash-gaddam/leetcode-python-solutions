class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        sub=[]
        nums.sort()
        def fun(index,path):
            if index == len(nums):
                sub.append(path.copy())
                return
            path.append(nums[index])
            fun(index+1,path)
            path.pop()
            while index+1 < len(nums) and nums[index] == nums[index+1]:
                index+=1
            fun(index+1,path)
        fun(0,[])
        return sub        