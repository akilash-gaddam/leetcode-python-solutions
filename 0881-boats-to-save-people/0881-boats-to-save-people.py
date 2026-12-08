class Solution(object):
    def numRescueBoats(self, people, limit):
        """
        :type people: List[int]
        :type limit: int
        :rtype: int
        """
        count=0
        l=0
        r=len(people)-1
        people.sort()
        while(l<=r):
            if people[l]+people[r] <= limit:
                l+=1
            count+=1
            r-=1
        return count
        