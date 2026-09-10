class Solution:
    def dfs(self,i,adj,vis):
        if vis[i]==1:
            return
        vis[i]=1
        for x in adj[i]:
            self.dfs(x,adj,vis)
    def countComponents(self, n: int, e: List[List[int]]) -> int:
        adj=[[] for _ in range(n)]
        for x in e:
            u=x[0]
            v=x[1]
            adj[u].append(v)
            adj[v].append(u)
        vis=[0]*(n+1)
        ans=0
        for i in range(0,n):
            if vis[i]==0:
                self.dfs(i,adj,vis)
                ans+=1
        return ans
    
        