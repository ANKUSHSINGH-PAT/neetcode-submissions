"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, inter: List[Interval]) -> bool:
        if len(inter)<=0:
            return True
        inter=sorted(inter,key=lambda x:x.start)
        st=inter[0].start
        en=inter[0].end
        for i in range(1,len(inter)):
            if inter[i].start>=en:
                st=min(st,inter[i].start)
                en=max(en,inter[i].end)
            else:
                return False
        return True

