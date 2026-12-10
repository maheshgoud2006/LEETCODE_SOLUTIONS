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


        for key,value in res.items():
            if value>n/2:
                return key
                    
        