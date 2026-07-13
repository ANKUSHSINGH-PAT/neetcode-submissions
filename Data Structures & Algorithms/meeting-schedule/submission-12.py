"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, interval: List[Interval]) -> bool:
        if len(interval)<=1:
            return True
        interval=sorted(interval,key=lambda x:x.start)
        st=interval[0].start
        en=interval[0].end
        for i in range(1,len(interval)):
            if en>interval[i].start:
                return False
            else:
                st=interval[i].start
                en=interval[i].end
        return True

