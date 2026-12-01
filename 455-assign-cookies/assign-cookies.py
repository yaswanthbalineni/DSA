class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        g.sort()
        s.sort()
        n=len(g)
        m=len(s)
        l=0
        r=0
        c=0
        while l<n and r<m:
            if s[r]>=g[l]:
                c+=1
                l+=1
            r+=1
        return c
        