class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        s=0
        s+=max(nums)
        return s*k+((k*(k-1))//2)
        

        