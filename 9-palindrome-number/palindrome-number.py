class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        pal=x
        rev=0
        while x>0:
            r=x%10
            rev=rev*10+r
            x=x//10
        if rev==pal:
            return True
        else:
            return False





        


        