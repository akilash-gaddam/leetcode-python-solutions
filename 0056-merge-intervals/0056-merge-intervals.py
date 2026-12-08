class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort()
        output=[intervals[0]]
        for s,e in intervals:
            lst=output[-1][1]
            if s<=lst:
                output[-1][1]= max(lst,e)
            else:
                output.append([s,e])
        return output