class Solution:
    def totalCost(self, costs: list[int], k: int, candidates: int) -> int:
        i,j=0,len(costs)-1
        l,r=[],[]
        for _ in range(candidates):
            if i<=j:
                heapq.heappush(l,costs[i])
                i+=1
            if i<=j:
                heapq.heappush(r,costs[j])
                j-=1
            
        res=0
        for _ in range(k):
            if not r or (l and l[0]<=r[0]):
                res+=heapq.heappop(l)
                if i<=j:
                    heapq.heappush(l,costs[i])
                    i+=1
            else:
                res+=heapq.heappop(r)
                if i<=j:
                    heapq.heappush(r,costs[j])
                    j-=1
        return res