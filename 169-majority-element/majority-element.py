class Solution(object):
    def majorityElement(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        res={}
        n=len(nums)
        for i in nums:
            res[i]=res.get(i,0)+1
            if res[i]>n//2:
                return i
                    
        