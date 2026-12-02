class Solution:
    def minGroups(self, intervals: list[list[int]]) -> int:
        # intervals.sort(key=lambda x:x[0])
        # n=len(intervals)
        # i=1
        # j=0
        # c=1
        # maxi=1
        # while i<n:
        #     if intervals[i][0]>intervals[j][1]:
        #         c-=1
        #         j+=1
        #     else:
        #         c+=1
        #         i+=1
        #     maxi=max(maxi,c)
        # return maxi


        intervals.sort()
        heap=[]
        for start,end in intervals:
            if heap and heap[0]<start:
                heapq.heappop(heap)
            heapq.heappush(heap,end)
        return len(heap)
            



        