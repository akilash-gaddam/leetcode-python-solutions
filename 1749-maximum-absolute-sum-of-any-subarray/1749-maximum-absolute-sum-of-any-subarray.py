class Solution:
    def maxAbsoluteSum(self, nums: list[int]) -> int:
        maxs=nums[0]
        mins=nums[0]
        max_sum=maxs
        min_sum=mins
        for i in nums[1:]:
            maxs=max(maxs+i,i)
            max_sum=max(max_sum,maxs)


            mins=min(mins+i,i)
            min_sum=min(mins,min_sum)
        max_sum=abs(max_sum)
        min_sum=abs(min_sum)
        return max_sum if max_sum > min_sum else min_sum

        