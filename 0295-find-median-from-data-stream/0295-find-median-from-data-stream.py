class MedianFinder:

    def __init__(self):
        self.arr=[]
        

    def addNum(self, num: int) -> None:
        left=0
        right=len(self.arr)
        while(left<right):
            mid=(left+right)//2
            if self.arr[mid]<num:
                left=mid+1
            else:
                right=mid 
        self.arr.insert(left,num)
    def findMedian(self) -> float:
        n=len(self.arr)
        mid=(n)//2
        if n%2 ==1:
            return self.arr[mid]/1.0
        return (self.arr[mid-1]+self.arr[mid])/2.0
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()