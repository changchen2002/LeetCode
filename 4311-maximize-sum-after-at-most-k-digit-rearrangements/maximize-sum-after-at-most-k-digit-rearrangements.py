class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        res=sum(nums)
        hp=[]

        for num in nums:
            old=num
            digits=[]
            while num:
                num,digit=divmod(num,10)
                digits.append(digit)
            new=0
            for digit in sorted(digits,reverse=True):
                new=new*10+digit
            gain=new-old
            heapq.heappush(hp,-gain)

        for _ in range(k):
            res-=heapq.heappop(hp)
        return res