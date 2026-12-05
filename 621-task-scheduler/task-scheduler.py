class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count=Counter(tasks)
        most=max(count, key=count.get)
        more=0
        for key,value in count.items():
            if value==count[most] and key!=most:
                more+=1
        withI=count[most]+n*(count[most]-1)+more
        return max(withI,len(tasks))
        