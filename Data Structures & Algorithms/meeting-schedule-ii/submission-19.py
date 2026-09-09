"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, interval: List[Interval]) -> int:
        if not interval:
            return 0
        pq=[]
        interval=sorted(interval,key=lambda x:x.start)
        heapq.heappush(pq,interval[0].end)
        for i in range(1,len(interval)):
            if interval[i].start>=pq[0]:
                heapq.heappop(pq)
            heapq.heappush(pq,interval[i].end)
        return len(pq)

        