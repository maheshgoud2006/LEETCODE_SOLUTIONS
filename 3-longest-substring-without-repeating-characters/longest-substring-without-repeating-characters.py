class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l=0
        res=0
        visited=set()
        for  r in s:
            while  r in visited:
                visited.remove(s[l])
                l+=1
            visited.add(r)

            res=max(res,len(visited))
        return res
            


        

        