class Solution(object):
    def permute(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        
        res=[]
      
        def backtrack(path):
            if len(path)==len(nums):
                res.append(path[:])
                return 

            

            for i in nums:
                if i not in path:
                    path.append(i)

                    backtrack(path)

                    path.pop()

        
        backtrack([])
        return res


        
        