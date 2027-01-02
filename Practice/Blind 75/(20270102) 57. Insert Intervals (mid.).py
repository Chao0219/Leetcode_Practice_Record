class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        placed = False
        ans = []
        for i in range(len(intervals)):
           
            
            if intervals[i][1] < newInterval[0]:
                # no touch new on left
                ans.append(intervals[i])
            elif intervals[i][0] > newInterval[1]:
                # no touch new on right
                if placed == False:
                    ans.append(newInterval)
                    placed = True
                ans.append(intervals[i])
            else:
                if placed == False:
                    newInterval=[min(intervals[i][0],newInterval[0]),max(intervals[i][1],newInterval[1])]
                
                
        if not placed:
            ans.append(newInterval)
        return ans
