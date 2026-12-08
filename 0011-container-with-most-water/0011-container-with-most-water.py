class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        most_water=0
        l=0
        r=len(height)-1
        while(l<=r):
            small=min(height[l],height[r])
            water=small*(r-l)
            most_water=max(most_water,water)
            if height[r]<height[l]:
                r-=1
            elif height[r]>height[l]:
                l+=1
            else:
                r-=1
        return most_water
        