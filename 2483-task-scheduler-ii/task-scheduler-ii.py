class Solution:
    def taskSchedulerII(self, tasks: list[int], space: int) -> int:
        day=1
        dic=defaultdict(int)
        for t in tasks:
            day=max(day,dic[t]+1)
            dic[t]=day+space
            day+=1
        return day-1



