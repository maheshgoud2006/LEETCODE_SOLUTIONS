class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        h_map={}
        for  i in nums:
            h_map[i]=h_map.get(i,0)+1
        for i in (h_map.keys()):
            if h_map[i]==1:
                return i
            

            
        