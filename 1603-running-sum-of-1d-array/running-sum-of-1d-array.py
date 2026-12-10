class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        res=[]
        sum=0
        for i in range(len(nums)):
            sum=sum+nums[i]
            res.append(sum)
        return res