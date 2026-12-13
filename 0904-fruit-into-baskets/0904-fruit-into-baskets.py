class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        d=defaultdict(int)
        start=0
        end=0
        max_len=0
        while end < len(fruits):
            d[fruits[end]]+=1
            while len(d) > 2:
                d[fruits[start]]-=1
                if (d[fruits[start]] == 0):
                    del d[fruits[start]]
                start +=1
            max_len=max(max_len,end-start+1)
            end+=1
        return max_len
        