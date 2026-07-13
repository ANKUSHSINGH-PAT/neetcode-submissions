"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, interval: List[Interval]) -> int:
        if len(interval)<1:
            return 0
        pq=[]
        interval=sorted(interval,key=lambda x:x.start)

        for i in range(0,len(interval)):
            if len(pq)>0 and pq[0]<=interval[i].start:
                heapq.heappop(pq)
            heapq.heappush(pq,interval[i].end)
        return len(pq)

        