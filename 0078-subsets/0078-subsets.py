class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        sub=[]
        def fun(index,path):
            if index == len(nums):
                sub.append(path.copy())
                return
            path.append(nums[index])
            fun(index+1,path)
            path.pop()
            fun(index+1,path)
        fun(0,[])
        return sub
        