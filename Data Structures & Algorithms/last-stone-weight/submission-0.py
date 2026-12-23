import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # given an array of integers stones
        # stones[i] represents the weight of the ith stone.

        # each step we choose the two heaviest stones, with weights x and y (x <= y), and smash them together
        # If x == y, both stones are destroyed
        # If x < y, the stone of weight x is destroyed, and the stone of weight y has new weight y - x

        # observations
        # we may need to use a max heap
        # we run a loop based on the length of our heap
        # if the length of the heap is less than 2 but greater than 0, return the last value in the heap
        # if the length == 0, return 0
        # else we pop the two largest values, they will be at the top since max heap
        # then we check:
        # if x == y, both stones are destroyed and go to next iteration
        # if x < y, x is destroyed and we need to compute y's new weight (y-x)
        # then put y back into our heap

        if len(stones) == 1:
            return stones[0]

        heap = stones[:]
        n = len(heap)

        # create max heap
        for i in range(n):
            heap[i] = -heap[i]
        heapq.heapify(heap)

        # run our loop to determine last stone
        while len(heap) > 0:
            if len(heap) == 1:
                return abs(heap[0])

            # pop off our two greatest values
            stoneY, stoneX = heapq.heappop(heap), heapq.heappop(heap)

            # check our conditions (x == y, x < y)
            if abs(stoneX) == abs(stoneY):
                continue
            elif abs(stoneX) < abs(stoneY):
                stoneY = abs(stoneY) - abs(stoneX)
                heapq.heappush(heap, -stoneY)

        return 0


