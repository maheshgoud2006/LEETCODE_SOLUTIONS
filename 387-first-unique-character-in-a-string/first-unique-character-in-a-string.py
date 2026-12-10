class Solution:
    def firstUniqChar(self, s: str) -> int:
        fq={}
        for i in s:
            fq[i]=fq.get(i,0)+1

        for i in range(len(s)):
            if fq[s[i]]==1:
                return i
        return -1

        