class Solution(object):
    def shipWithinDays(self, weights, days):
        """
        :type weights: List[int]
        :type days: int
        :rtype: int
        """
        left=max(weights)
        right=sum(weights)

        while left< right:

            mid =(left+right)//2

            day_count=1
            total=0

            for w in weights:
                if total+w>mid:
                    day_count+=1
                    total=0
                total+=w

            if day_count<=days:
                right=mid
            else:
                left=mid+1
        return left



        







        