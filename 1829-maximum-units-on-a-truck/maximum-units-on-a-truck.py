class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x:x[1], reverse=True)
        units=0
        for boxes,unit in boxTypes:
            if truckSize==0:
                 break

            take=min(truckSize,boxes)
            units+=take*unit
            truckSize-=take
        
        return units


        