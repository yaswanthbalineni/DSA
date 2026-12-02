class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:
        intervals.sort(key=lambda x:x[1])
        c=0
        lastend=float('-inf')
        for start,end in intervals:
            if start>=lastend:
                lastend=end
            else:
                c+=1
        return c

        