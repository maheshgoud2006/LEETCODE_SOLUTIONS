class Solution(object):
    def floodFill(self, image, sr, sc, color):
        """
        :type image: List[List[int]]
        :type sr: int
        :type sc: int
        :type color: int
        :rtype: List[List[int]]
        """
        row,col=len(image), len(image[0])

        original=image[sr][sc]

        if original==color:
            return image




        def dfs(r,c):
            if -1 in (r,c) or c==col or r==row or image[r][c]!=original:
                return 
            image[r][c]=color

            dfs(r+1, c)  
            dfs(r-1, c)  
            dfs(r, c+1)  
            dfs(r, c-1) 

        dfs(sr,sc)

        return image



        
        