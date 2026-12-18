class Solution:
    def findChampion(self, grid: List[List[int]]) -> int:
        max_count=0
        index=0
        for i in range(len(grid)):
            counter=grid[i].count(1)
            if max_count<counter:
                max_count = counter
                index=i
        return index
        