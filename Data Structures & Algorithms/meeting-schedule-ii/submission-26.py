"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, inter: List[Interval]) -> int:
        if len(inter)<=0:
            return 0
        inter=sorted(inter,key=lambda x:x.start)
        st=inter[0].start
        en=inter[0].end
        pq=[]
        heapq.heappush(pq,en)
        for i in range(1,len(inter)):
            if inter[i].start>=pq[0]:
                heapq.heappop(pq) 
            heapq.heappush(pq,inter[i].end)
        return len(pq)
            
        