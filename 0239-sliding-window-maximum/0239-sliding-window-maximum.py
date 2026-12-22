import heapq
class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        s=[(-nums[i],i) for i in range(k)]
        heapq.heapify(s)
        arr=[-s[0][0]]
        left=1
        right=k
        while right<len(nums):
            heapq.heappush(s,(-nums[right],right))
            while s[0][1]<left:
                heapq.heappop(s)
            arr.append(-s[0][0])
            left+=1
            right+=1
        return arr