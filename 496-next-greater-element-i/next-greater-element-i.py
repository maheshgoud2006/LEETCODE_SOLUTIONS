class Solution(object):
    def nextGreaterElement(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        stack=[]
        res={}
        for i in nums2:
            while stack and i > stack[-1]:
                nums=stack.pop()
                res[nums]=i
            stack.append(i)

        for i in stack:
            res[i]=-1
            

        ans=[]
        for i in nums1:
            ans.append(res[i])
        return ans




        

        




        