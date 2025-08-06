
def merge(intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        if not intervals:
            return []
        
        intervals.sort(key=lambda i: i[0])

        res = []
        prev = intervals[0]
        
        for current in intervals[1:]:
            if current[0] <= prev[1]:
#             # Update the end of the previous interval if the current one extends beyond it
                prev[1] = max(prev[1], current[1])
            else:
            # Otherwise, add the previous interval to the result and move to the next
                res.append(prev)
                prev = current
                
        res.append(prev)
        return res 

   
        
intervals = [[1,3],[2,6],[8,10],[15,18]]
print(merge(intervals))