class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n= len(isConnected)
        visited=set()
        count=0


        for i in range(n):
            if i  not in visited:
                count+=1
                queue=[i]
                visited.add(i)

                while queue:
                    node=queue.pop(0)

                    for nei in range(n):
                        if isConnected[node][nei]==1 and nei not in visited:
                            visited.add(nei)

                            queue.append(nei)


        return count 

        