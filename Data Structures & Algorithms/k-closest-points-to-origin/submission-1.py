import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        if k <= 0:
            return []
        heap = [(x*x + y*y, x, y) for x, y in points]
        #print("heap: ", heap)
        heapq.heapify(heap)
        return [[x, y] for _, x, y in (heapq.heappop(heap) for _ in range(k))]
