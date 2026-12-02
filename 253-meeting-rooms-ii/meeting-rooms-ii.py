class Solution:
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        hp=[]
        intervals.sort()
        for s,e in intervals:
            if hp and hp[0]<=s:
                heapq.heappop(hp)
            heapq.heappush(hp,e)
        return len(hp)