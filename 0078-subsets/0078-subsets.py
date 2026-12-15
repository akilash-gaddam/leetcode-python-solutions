class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result=[]
        def sub(index,curr=None):
            if curr is None:
                curr=[]
            if index==len(nums):
                result.append(list(curr))
                return
            curr.append(nums[index])
            sub(index+1,curr)
            curr.pop()
            sub(index+1,curr)
        sub(0,[])
        return result
        