class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res=[]
        def backtrack(openn , close,path ):
            if n+n==len(path):
                res.append(path)
                return 

            if openn<n:
                backtrack(openn+1,close,path+"(")
            if close<openn:
                backtrack(openn,close+1,path+")")
        
        backtrack(0,0,"")
        return res
        
        