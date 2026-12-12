import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heapq.heapify_max(nums)
        recent=float("inf")
        for i in range(k):
            recent=heapq.heappop_max(nums)
        return recent
        