class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort()
        res,time=0,intervals[0][0]
        for s,e in intervals:
            if s>=time:
                time=e
            else:
                res+=1
                time=min(time,e)
        return res


