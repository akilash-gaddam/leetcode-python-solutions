class Solution:
    def corpFlightBookings(self, bookings: list[list[int]], n: int) -> list[int]:
        nums=[0]*(n+2)

        for i,j,k in bookings:
            nums[i]+=k
            nums[j+1]-=k
        for i in range(1,n+1):
            nums[i]+=nums[i-1]
        return nums[1:n+1]



        