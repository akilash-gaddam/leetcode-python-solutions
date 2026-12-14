class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        arr=[]
        subarr=[]
        self.sets(nums,0,arr,subarr)
        return arr

    def sets(self,nums,index,arr,subarr):
        if index == len(nums):
            arr.append(subarr.copy())
            return
        subarr.append(nums[index])
        self.sets(nums,index+1,arr,subarr)
        subarr.pop()
        self.sets(nums,index+1,arr,subarr)
        
        