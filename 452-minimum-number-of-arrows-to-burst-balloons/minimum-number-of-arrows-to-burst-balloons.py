class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort()
        preS,preE=points[0]
        res=1
        for s,e in points[1:]:
            if s<=preE:
                preE=min(preE,e)
                preS=max(preS,s)
            else:
                res+=1
                preE=e
        return res
