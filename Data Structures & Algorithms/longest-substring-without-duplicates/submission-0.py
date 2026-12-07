class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        st=0
        en=0
        ans=0
        mp=defaultdict(int)
        while en<len(s):
            mp[s[en]]+=1
            while st<=en and mp[s[en]]>1:
                mp[s[st]]-=1
                st+=1
            ans=max(ans,en-st+1)
            en+=1
        return ans
        