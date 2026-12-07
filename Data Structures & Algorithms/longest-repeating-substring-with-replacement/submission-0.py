class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        ma=0
        mp=defaultdict(int)
        win=0
        st=0
        en=0
        ans=0
        while en<len(s):
            mp[s[en]]+=1
            ma=max(ma,mp[s[en]])
            win=en-st+1
            while st<=en and (win-ma)>k:
                mp[s[st]]-=1
                st+=1
                win=en-st+1
            ans=max(ans,win)
            en+=1
        return ans
            
        