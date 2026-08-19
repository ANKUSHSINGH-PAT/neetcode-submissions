class Solution:
    def groupAnagrams(self, st: List[str]) -> List[List[str]]:
        mp=defaultdict(list)
        for x in st:
            temp=''.join(sorted(x))
            mp[temp].append(x)
        ans=list(mp.values())
        return ans

        