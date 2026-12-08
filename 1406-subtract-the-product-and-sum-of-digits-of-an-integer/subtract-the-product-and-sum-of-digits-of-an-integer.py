class Solution(object):
    def subtractProductAndSum(self, n):
        """
        :type n: int
        :rtype: int
        """
        sum=0
        product=1
        r=0
        while n>0:
            r=n%10
            sum+=r
            product*=r
            n=n//10
        return product-sum
        