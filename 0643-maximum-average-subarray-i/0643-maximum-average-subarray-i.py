class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        l=0
        s=sum(nums[0:k])
        r=k
        ms=s
        while(r<len(nums)):
            s-=nums[l]
            l+=1
            s+=nums[r]
            r+=1
            ms=max(s,ms)
        return ms/k